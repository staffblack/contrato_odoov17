# -*- coding: utf-8 -*-
"""
Módulo de gestión de monedas y cálculos para contratos de venta
Incluye conversión automática, desglose por etapas y formateo de montos
"""

import logging
from datetime import datetime
from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError

_logger = logging.getLogger(__name__)


class CurrencyCalculation(models.Model):
    """Modelo para cálculos avanzados de monedas y pagos por etapas"""
    
    _name = 'sale.contract.currency'
    _description = 'Gestión de monedas y cálculos de contratos'
    
    # Campos básicos
    name = fields.Char('Descripción', required=True)
    contract_id = fields.Many2one('sale.contract', 'Contrato', ondelete='cascade')
    source_currency_id = fields.Many2one('res.currency', 'Moneda origen', default=lambda self: self.env.ref('base.USD'))
    target_currency_id = fields.Many2one('res.currency', 'Moneda destino', required=True)
    exchange_rate = fields.Float('Tasa de cambio', digits=(12, 6))
    exchange_rate_date = fields.Date('Fecha de cotización', default=fields.Date.today)
    
    # Campos de cálculo
    amount_usd = fields.Float('Monto USD', digits=(12, 2))
    amount_local = fields.Float('Monto moneda local', digits=(12, 2))
    subtotal = fields.Float('Subtotal', digits=(12, 2))
    tax_amount = fields.Float('Impuestos', digits=(12, 2))
    total_amount = fields.Float('Total', digits=(12, 2))
    amount_text = fields.Text('Monto en texto')
    
    # Desglose por etapas
    payment_stage_1_percent = fields.Float('% Etapa 1', default=50.0)
    payment_stage_1_amount = fields.Float('Monto Etapa 1', digits=(12, 2))
    payment_stage_1_text = fields.Text('Etapa 1 en texto')
    
    payment_stage_2_percent = fields.Float('% Etapa 2', default=50.0)
    payment_stage_2_amount = fields.Float('Monto Etapa 2', digits=(12, 2))
    payment_stage_2_text = fields.Text('Etapa 2 en texto')
    
    # Campos de estado
    is_auto_converted = fields.Boolean('Conversión automática', default=True)
    is_calculated = fields.Boolean('Calculado', default=False)
    calculation_date = fields.Datetime('Fecha de cálculo', default=fields.Datetime.now)
    
    @api.model
    def create(self, vals):
        """Crear registro con cálculos automáticos"""
        currency_calc = super(CurrencyCalculation, self).create(vals)
        if currency_calc.is_auto_converted:
            currency_calc.action_calculate_all()
        return currency_calc
    
    def action_calculate_all(self):
        """Ejecutar todos los cálculos automáticamente"""
        self.ensure_one()
        
        try:
            # 1. Obtener tasa de cambio
            self._get_exchange_rate()
            
            # 2. Convertir monto
            self._convert_currency()
            
            # 3. Calcular subtotales y totales
            self._calculate_subtotals_taxes()
            
            # 4. Desglose por etapas
            self._calculate_payment_stages()
            
            # 5. Formateo en texto
            self._format_amounts_to_text()
            
            self.is_calculated = True
            self.calculation_date = fields.Datetime.now()
            
        except Exception as e:
            _logger.error(f"Error en cálculo de moneda: {str(e)}")
            raise UserError(f"Error en cálculos: {str(e)}")
    
    def _get_exchange_rate(self):
        """Obtener tasa de cambio desde Odoo o calcular"""
        self.ensure_one()
        
        if self.exchange_rate <= 0:
            # Buscar tasa existente
            rate = self.env['res.currency.rate'].search([
                ('currency_id', '=', self.target_currency_id.id),
                ('name', '<=', self.exchange_rate_date)
            ], order='name desc', limit=1)
            
            if rate:
                # Odoo almacena la tasa como cantidad de moneda extranjera por 1 unidad de moneda base
                # Para USD a otra moneda: rate = cantidad_moneda_local / 1_USD
                self.exchange_rate = rate.rate
            else:
                # Usar tasa manual
                if not self.exchange_rate or self.exchange_rate <= 0:
                    raise UserError(_("No se pudo obtener tasa de cambio para %s") % self.target_currency_id.name)
    
    def _convert_currency(self):
        """Convertir monto de USD a moneda local"""
        self.ensure_one()
        
        if self.exchange_rate <= 0:
            self._get_exchange_rate()
        
        # Convertir USD a moneda local
        self.amount_local = self.amount_usd * self.exchange_rate
        self.subtotal = self.amount_local
    
    def _calculate_subtotals_taxes(self):
        """Calcular subtotales y agregar impuestos"""
        self.ensure_one()
        
        # Obtener configuración de impuestos
        tax_ids = self.contract_id.fiscal_position_id.tax_ids if self.contract_id.fiscal_position_id else []
        
        total_taxes = 0.0
        for tax_line in tax_ids:
            if tax_line.tax_src_id:
                # Calcular impuesto sobre subtotal
                tax_amount = self.subtotal * (tax_line.tax_src_id.amount / 100)
                total_taxes += tax_amount
        
        self.tax_amount = total_taxes
        self.total_amount = self.subtotal + self.tax_amount
    
    def _calculate_payment_stages(self):
        """Calcular desglose de pagos por etapas"""
        self.ensure_one()
        
        # Etapa 1: Pago inicial (firma)
        self.payment_stage_1_amount = (self.total_amount * self.payment_stage_1_percent) / 100
        
        # Etapa 2: Pago final (entrega)
        self.payment_stage_2_amount = (self.total_amount * self.payment_stage_2_percent) / 100
        
        # Validar que suma de etapas = total
        total_stages = self.payment_stage_1_amount + self.payment_stage_2_amount
        if abs(total_stages - self.total_amount) > 0.01:
            # Ajustar última etapa
            self.payment_stage_2_amount = self.total_amount - self.payment_stage_1_amount
    
    def _format_amounts_to_text(self):
        """Formatear montos en texto en español"""
        self.ensure_one()
        
        # Formatear total
        self.amount_text = self._number_to_words(self.total_amount, self.target_currency_id.name)
        
        # Formatear etapas
        self.payment_stage_1_text = self._number_to_words(
            self.payment_stage_1_amount, self.target_currency_id.name
        )
        self.payment_stage_2_text = self._number_to_words(
            self.payment_stage_2_amount, self.target_currency_id.name
        )
    
    def _number_to_words(self, amount, currency_name):
        """Convertir número a palabras en español"""
        try:
            # Separar parte entera y decimal
            integer_part = int(amount)
            decimal_part = int(round((amount - integer_part) * 100))
            
            # Convertir parte entera
            words = self._convert_integer_to_words(integer_part)
            
            # Agregar moneda
            currency_words = self._get_currency_words(integer_part, currency_name)
            
            result = f"{words} {currency_words}"
            
            # Agregar centavos si existen
            if decimal_part > 0:
                decimal_words = self._convert_integer_to_words(decimal_part)
                if currency_name.lower() in ['usd', 'dollar', 'dólar', 'pesos', 'peso']:
                    cent_name = "centavos" if decimal_part != 1 else "centavo"
                else:
                    cent_name = "centavos"
                result += f" con {decimal_words} {cent_name}"
            
            return result.title()
            
        except Exception as e:
            _logger.warning(f"Error formateando cantidad {amount}: {str(e)}")
            return f"{amount:,.2f} {currency_name}"
    
    def _convert_integer_to_words(self, number):
        """Convertir número entero a palabras en español"""
        if number == 0:
            return "cero"
        
        if number < 0:
            return f"menos {self._convert_integer_to_words(abs(number))}"
        
        units = [
            "", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve",
            "diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete",
            "dieciocho", "diecinueve"
        ]
        
        tens = [
            "", "", "veinte", "treinta", "cuarenta", "cincuenta", "sesenta",
            "setenta", "ochenta", "noventa"
        ]
        
        hundreds = [
            "", "ciento", "doscientos", "trescientos", "cuatrocientos", "quinientos",
            "seiscientos", "setecientos", "ochocientos", "novecientos"
        ]
        
        if number < 20:
            return units[number]
        elif number < 100:
            if number % 10 == 0:
                return tens[number // 10]
            else:
                if number < 30:
                    return f"veinti{units[number % 10]}"
                else:
                    return f"{tens[number // 10]} y {units[number % 10]}"
        elif number < 1000:
            if number == 100:
                return "cien"
            else:
                return f"{hundreds[number // 100]} {self._convert_integer_to_words(number % 100)}"
        elif number < 1000000:
            thousands = number // 1000
            remainder = number % 1000
            if thousands == 1:
                return f"mil {self._convert_integer_to_words(remainder)}"
            else:
                return f"{self._convert_integer_to_words(thousands)} mil {self._convert_integer_to_words(remainder)}"
        elif number < 1000000000:
            millions = number // 1000000
            remainder = number % 1000000
            if millions == 1:
                return f"un millón {self._convert_integer_to_words(remainder)}"
            else:
                return f"{self._convert_integer_to_words(millions)} millones {self._convert_integer_to_words(remainder)}"
        else:
            return str(number)  # Para números muy grandes, devolver el número
    
    def _get_currency_words(self, amount, currency_name):
        """Obtener forma plural/singular de la moneda"""
        currency_map = {
            'USD': ('dólar', 'dólares'),
            'EUR': ('euro', 'euros'),
            'MXN': ('peso', 'pesos'),
            'COP': ('peso', 'pesos'),
            'ARS': ('peso', 'pesos'),
            'PEN': ('sol', 'soles'),
            'CLP': ('peso', 'pesos'),
            'UYU': ('peso', 'pesos'),
            'BOB': ('boliviano', 'bolivianos'),
            'PYG': ('guaraní', 'guaraníes'),
            'CRC': ('colón', 'colones'),
            'PAB': ('balboa', 'balboas'),
            'DOP': ('peso', 'pesos'),
            'GTQ': ('quetzal', 'quetzales'),
            'HNL': ('lempira', 'lempiras'),
            'NIO': ('córdoba', 'córdobas'),
            'CRC': ('colón', 'colones'),
            'CAD': ('dólar', 'dólares'),
            'GBP': ('libra', 'libras'),
            'JPY': ('yen', 'yenes'),
            'CNY': ('yuan', 'yuanes'),
            'AUD': ('dólar', 'dólares'),
            'NZD': ('dólar', 'dólares'),
            'CHF': ('franco', 'francos'),
            'SEK': ('corona', 'coronas'),
            'NOK': ('corona', 'coronas'),
            'DKK': ('corona', 'coronas'),
            'PLN': ('zloty', 'zlotys'),
            'CZK': ('corona', 'coronas'),
            'HUF': ('forinto', 'forintos'),
            'RON': ('leu', 'leus'),
            'BGN': ('lev', 'levs'),
            'HRK': ('kuna', 'kunas'),
            'RSD': ('dinar', 'dinars'),
            'RUB': ('rublo', 'rublos'),
            'UAH': ('grivna', 'grivnas'),
            'TRY': ('lira', 'liras'),
            'ILS': ('séquel', 'séquels'),
            'AED': ('dírham', 'dírhams'),
            'SAR': ('rial', 'rials'),
            'QAR': ('rial', 'rials'),
            'KWD': ('dinar', 'dinars'),
            'BHD': ('dinar', 'dinars'),
            'OMR': ('rial', 'rials'),
            'JOD': ('dinar', 'dinars'),
            'LBP': ('libra', 'libras'),
            'EGP': ('libra', 'libras'),
            'TND': ('dinar', 'dinars'),
            'MAD': ('dirham', 'dirhams'),
            'ZAR': ('rand', 'rands')
        }
        
        if currency_name.upper() in currency_map:
            singular, plural = currency_map[currency_name.upper()]
            return singular if amount == 1 else plural
        else:
            return currency_name
    
    @api.onchange('amount_usd', 'target_currency_id', 'payment_stage_1_percent')
    def onchange_recalculate_all(self):
        """Recalcular todo cuando cambian los valores principales"""
        if self.amount_usd and self.target_currency_id:
            self.action_calculate_all()
    
    @api.onchange('payment_stage_2_percent')
    def onchange_payment_stage_2(self):
        """Ajustar automáticamente el porcentaje de la etapa 2"""
        if self.payment_stage_2_percent:
            self.payment_stage_1_percent = 100.0 - self.payment_stage_2_percent
    
    def action_update_exchange_rate(self):
        """Actualizar tasa de cambio"""
        self.ensure_one()
        self._get_exchange_rate()
        if self.is_auto_converted:
            self.action_calculate_all()
    
    def get_payment_schedule(self):
        """Obtener cronograma de pagos"""
        self.ensure_one()
        
        return {
            'stage_1': {
                'percentage': self.payment_stage_1_percent,
                'amount': self.payment_stage_1_amount,
                'description': f"Pago inicial ({self.payment_stage_1_percent}%)",
                'text': self.payment_stage_1_text,
                'due_date': self.contract_id.date_start
            },
            'stage_2': {
                'percentage': self.payment_stage_2_percent,
                'amount': self.payment_stage_2_amount,
                'description': f"Pago final ({self.payment_stage_2_percent}%)",
                'text': self.payment_stage_2_text,
                'due_date': self.contract_id.date_end
            }
        }


class ContractCurrencyMixin(models.AbstractModel):
    """Mixin para agregar funcionalidad de monedas a modelos de contrato"""
    
    _name = 'contract.currency.mixin'
    _description = 'Mixin para cálculos de monedas en contratos'
    
    # Campos relacionados con monedas
    currency_calc_ids = fields.One2many('sale.contract.currency', 'contract_id', 'Cálculos de Moneda')
    primary_currency_calc_id = fields.Many2one('sale.contract.currency', 'Cálculo Principal')
    show_currency_info = fields.Boolean('Mostrar info de moneda', default=True)
    
    # Campos de totales
    total_usd = fields.Float('Total USD', compute='_compute_totals', store=True)
    total_local = fields.Float('Total moneda local', compute='_compute_totals', store=True)
    total_taxes = fields.Float('Total impuestos', compute='_compute_totals', store=True)
    grand_total = fields.Float('Gran total', compute='_compute_totals', store=True)
    
    @api.depends('currency_calc_ids')
    def _compute_totals(self):
        """Calcular totales desde cálculos de moneda"""
        for record in self:
            if not record.currency_calc_ids:
                record.total_usd = 0
                record.total_local = 0
                record.total_taxes = 0
                record.grand_total = 0
            else:
                total_usd = sum(calc.amount_usd for calc in record.currency_calc_ids)
                total_local = sum(calc.amount_local for calc in record.currency_calc_ids)
                total_taxes = sum(calc.tax_amount for calc in record.currency_calc_ids)
                grand_total = total_local + total_taxes
                
                record.total_usd = total_usd
                record.total_local = total_local
                record.total_taxes = total_taxes
                record.grand_total = grand_total
    
    def action_calculate_all_currencies(self):
        """Recalcular todas las monedas del contrato"""
        self.ensure_one()
        for calc in self.currency_calc_ids:
            calc.action_calculate_all()
    
    def action_add_currency_calculation(self):
        """Agregar nuevo cálculo de moneda"""
        self.ensure_one()
        
        return {
            'type': 'ir.actions.act_window',
            'name': 'Nuevo Cálculo de Moneda',
            'res_model': 'sale.contract.currency',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_contract_id': self.id,
                'default_target_currency_id': self.env.company.currency_id.id
            }
        }