# -*- coding: utf-8 -*-
from datetime import datetime, date, timedelta
from dateutil.relativedelta import relativedelta
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError
from odoo.tools import float_round, float_compare
import logging

_logger = logging.getLogger(__name__)


class Contract(models.Model):
    """Modelo de Contratos de Prestación de Servicios Profesionales"""
    _name = 'contract.contract'
    _description = 'Contrato de Prestación de Servicios'
    _inherit = ['mail.thread', 'mail.activity.mixin', 'portal.mixin']
    _order = 'create_date desc'
    _sql_constraints = [
        ('contract_number_unique', 'unique(numero_contrato)', 
         'El número de contrato debe ser único.'),
    ]

    # === CAMPOS BÁSICOS ===
    numero_contrato = fields.Char(
        string='Número de Contrato',
        readonly=True,
        default=lambda self: _('Nuevo'),
        help='Número único del contrato'
    )
    
    name = fields.Char(
        string='Nombre del Contrato',
        required=True,
        tracking=True,
        help='Nombre descriptivo del contrato'
    )
    
    descripcion_contrato = fields.Text(
        string='Descripción General',
        help='Descripción general del objeto del contrato'
    )
    
    # === VINCULACIÓN CON SALE.ORDER ===
    sale_order_id = fields.Many2one(
        'sale.order',
        string='Orden de Venta',
        ondelete='cascade',
        tracking=True,
        help='Orden de venta relacionada con este contrato'
    )
    
    sale_order_line_ids = fields.One2many(
        'sale.order.line',
        related='sale_order_id.order_line',
        string='Líneas de Orden de Venta'
    )
    
    # === INFORMACIÓN DE PARTES ===
    partner_id = fields.Many2one(
        'res.partner',
        string='Cliente/Contratante',
        required=True,
        tracking=True,
        help='Cliente que contrata el servicio'
    )
    
    company_id = fields.Many2one(
        'res.company',
        string='Empresa',
        required=True,
        default=lambda self: self.env.company,
        tracking=True,
        help='Empresa que presta el servicio'
    )
    
    # Información del contratado (empresa)
    contratado_representante = fields.Char(
        string='Representante Legal',
        related='company_id.representative_name',
        help='Representante legal de la empresa'
    )
    
    contratado_cedula = fields.Char(
        string='Cédula Representante',
        related='company_id.representative_id',
        help='Cédula del representante legal'
    )
    
    contratado_ruc = fields.Char(
        string='RUC Empresa',
        related='company_id.vat',
        help='RUC de la empresa'
    )
    
    # Información del contratante (cliente)
    contratante_cedula = fields.Char(
        string='Cédula del Cliente',
        related='partner_id.cedula',
        help='Cédula de identidad del cliente'
    )
    
    # === FECHAS IMPORTANTES ===
    fecha_firma = fields.Date(
        string='Fecha de Firma',
        default=fields.Date.today,
        required=True,
        tracking=True,
        help='Fecha de firma del contrato'
    )
    
    fecha_inicio = fields.Date(
        string='Fecha de Inicio',
        required=True,
        tracking=True,
        help='Fecha de inicio de los servicios'
    )
    
    fecha_fin = fields.Date(
        string='Fecha de Finalización',
        required=True,
        tracking=True,
        help='Fecha estimada de finalización'
    )
    
    # === SERVICIOS DETALLADOS ===
    servicios_ids = fields.One2many(
        'contract.servicio',
        'contract_id',
        string='Servicios Contratados',
        copy=True,
        help='Detalle de los servicios incluidos'
    )
    
    servicios_detalle = fields.Text(
        string='Descripción Detallada de Servicios',
        compute='_compute_servicios_detalle',
        store=True,
        help='Descripción detallada de todos los servicios'
    )
    
    # === MONTOS Y PAGOS ===
    currency_id = fields.Many2one(
        'res.currency',
        string='Moneda',
        default=lambda self: self.env.company.currency_id,
        required=True,
        help='Moneda del contrato'
    )
    
    subtotal = fields.Monetary(
        string='Subtotal',
        compute='_compute_amounts',
        store=True,
        help='Subtotal antes de impuestos'
    )
    
    tax_amount = fields.Monetary(
        string='Impuestos',
        compute='_compute_amounts',
        store=True,
        help='Monto total de impuestos'
    )
    
    total_amount = fields.Monetary(
        string='Total',
        compute='_compute_amounts',
        store=True,
        tracking=True,
        help='Total del contrato'
    )
    
    paid_amount = fields.Monetary(
        string='Monto Pagado',
        compute='_compute_paid_amount',
        store=True,
        help='Monto total pagado'
    )
    
    pending_amount = fields.Monetary(
        string='Monto Pendiente',
        compute='_compute_pending_amount',
        store=True,
        help='Monto pendiente por pagar'
    )
    
    # === TÉRMINOS DE PAGO ===
    payment_term_id = fields.Many2one(
        'account.payment.term',
        string='Término de Pago',
        help='Término de pago del contrato'
    )
    
    payment_term_details = fields.Text(
        string='Detalles de Términos de Pago',
        help='Descripción detallada de los términos de pago'
    )
    
    # === CUENTAS BANCARIAS ===
    bank_account_ids = fields.Many2many(
        'res.partner.bank',
        string='Cuentas Bancarias',
        compute='_compute_bank_accounts',
        store=True,
        help='Cuentas bancarias para pagos'
    )
    
    bank_account_details = fields.Text(
        string='Información Bancaria',
        compute='_compute_bank_account_details',
        store=True,
        help='Detalles de las cuentas bancarias'
    )
    
    # === ESTADOS ===
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('sent', 'Enviado'),
        ('confirmed', 'Confirmado'),
        ('in_progress', 'En Progreso'),
        ('completed', 'Completado'),
        ('cancelled', 'Cancelado'),
        ('expired', 'Expirado'),
    ], string='Estado', default='draft', tracking=True)
    
    # === ANEXOS Y DOCUMENTOS ===
    anexos_ids = fields.One2many(
        'contract.anexo',
        'contract_id',
        string='Anexos',
        help='Documentos anexos al contrato'
    )
    
    attachment_ids = fields.Many2many(
        'ir.attachment',
        string='Adjuntos',
        help='Archivos adjuntos al contrato'
    )
    
    # === OBLIGACIONES ===
    obligaciones_contratado = fields.Html(
        string='Obligaciones del Contratado',
        help='Descripción de las obligaciones de la empresa'
    )
    
    obligaciones_contratante = fields.Html(
        string='Obligaciones del Contratante',
        help='Descripción de las obligaciones del cliente'
    )
    
    # === CLÁUSULAS ESPECIALES ===
    clausulas_especiales = fields.Html(
        string='Cláusulas Especiales',
        help='Cláusulas especiales del contrato'
    )
    
    # === JURISDICCIÓN Y RESOLUCIÓN DE CONFLICTOS ===
    metodo_resolucion = fields.Selection([
        ('arbitraje', 'Arbitraje'),
        ('mediacion', 'Mediación'),
        ('jurisdiccion_ordinaria', 'Jurisdicción Ordinaria'),
    ], string='Método de Resolución', default='arbitraje')
    
    centro_arbitraje = fields.Char(
        string='Centro de Arbitraje',
        default='Cámara de Comercio de Quito'
    )
    
    # === INFORMACIÓN ADICIONAL ===
    observaciones = fields.Text(
        string='Observaciones',
        help='Observaciones adicionales'
    )
    
    internal_notes = fields.Text(
        string='Notas Internas',
        help='Notas internas para la empresa'
    )
    
    # === CAMPOS COMPUTADOS ===
    duracion_dias = fields.Integer(
        string='Duración (días)',
        compute='_compute_duracion',
        store=True,
        help='Duración total del contrato en días'
    )
    
    dias_vencimiento = fields.Integer(
        string='Días para Vencimiento',
        compute='_compute_dias_vencimiento',
        store=True,
        help='Días restantes para el vencimiento'
    )
    
    is_expired = fields.Boolean(
        string='¿Expirado?',
        compute='_compute_is_expired',
        store=True,
        help='Indica si el contrato ha expirado'
    )
    
    # === MÉTODOS COMPUTADOS =====================================================
    
    @api.depends('servicios_ids.precio', 'servicios_ids.cantidad')
    def _compute_amounts(self):
        """Calcula subtotal, impuestos y total del contrato"""
        for contract in self:
            subtotal = sum(servicio.precio * servicio.cantidad 
                          for servicio in contract.servicios_ids)
            
            # Calcular impuestos (12% IVA en Ecuador)
            tax_amount = subtotal * 0.12
            
            contract.subtotal = subtotal
            contract.tax_amount = tax_amount
            contract.total_amount = subtotal + tax_amount
    
    @api.depends('sale_order_id.invoice_ids.payment_state')
    def _compute_paid_amount(self):
        """Calcula el monto pagado basado en las facturas relacionadas"""
        for contract in self:
            if contract.sale_order_id:
                paid = sum(inv.amount_total - inv.amount_residual 
                          for inv in contract.sale_order_id.invoice_ids 
                          if inv.payment_state in ['paid', 'in_payment'])
                contract.paid_amount = paid
            else:
                contract.paid_amount = 0.0
    
    @api.depends('total_amount', 'paid_amount')
    def _compute_pending_amount(self):
        """Calcula el monto pendiente por pagar"""
        for contract in self:
            contract.pending_amount = contract.total_amount - contract.paid_amount
    
    @api.depends('servicios_ids')
    def _compute_servicios_detalle(self):
        """Genera la descripción detallada de servicios"""
        for contract in self:
            if contract.servicios_ids:
                detalles = []
                for servicio in contract.servicios_ids:
                    detalle = f"• {servicio.name}"
                    if servicio.descripcion:
                        detalle += f": {servicio.descripcion}"
                    detalle += f" - Cantidad: {servicio.cantidad} - Precio: {servicio.precio}"
                    detalles.append(detalle)
                contract.servicios_detalle = '\n'.join(detalles)
            else:
                contract.servicios_detalle = ''
    
    @api.depends('company_id')
    def _compute_bank_accounts(self):
        """Obtiene las cuentas bancarias de la empresa"""
        for contract in self:
            if contract.company_id:
                contract.bank_account_ids = self.env['res.partner.bank'].search([
                    ('partner_id', '=', contract.company_id.partner_id.id)
                ])
            else:
                contract.bank_account_ids = False
    
    @api.depends('bank_account_ids')
    def _compute_bank_account_details(self):
        """Genera el texto detallado de cuentas bancarias"""
        for contract in self:
            if contract.bank_account_ids:
                detalles = []
                for cuenta in contract.bank_account_ids:
                    banco = cuenta.bank_id.name if cuenta.bank_id else 'Banco'
                    tipo_cuenta = dict(cuenta._fields['account_type'].selection).get(cuenta.account_type, '')
                    detalles.append(f"{banco}: {cuenta.acc_number} ({tipo_cuenta})")
                contract.bank_account_details = '\n'.join(detalles)
            else:
                contract.bank_account_details = ''
    
    @api.depends('fecha_inicio', 'fecha_fin')
    def _compute_duracion(self):
        """Calcula la duración del contrato en días"""
        for contract in self:
            if contract.fecha_inicio and contract.fecha_fin:
                delta = contract.fecha_fin - contract.fecha_inicio
                contract.duracion_dias = delta.days
            else:
                contract.duracion_dias = 0
    
    @api.depends('fecha_fin')
    def _compute_dias_vencimiento(self):
        """Calcula los días restantes para el vencimiento"""
        today = date.today()
        for contract in self:
            if contract.fecha_fin:
                delta = contract.fecha_fin - today
                contract.dias_vencimiento = delta.days
            else:
                contract.dias_vencimiento = 0
    
    @api.depends('dias_vencimiento')
    def _compute_is_expired(self):
        """Determina si el contrato ha expirado"""
        for contract in self:
            contract.is_expired = contract.dias_vencimiento < 0
    
    # === MÉTODOS ONCHANGE =======================================================
    
    @api.onchange('fecha_inicio')
    def _onchange_fecha_inicio(self):
        """Ajusta la fecha fin al cambiar fecha inicio"""
        if self.fecha_inicio:
            # Por defecto 30 días de duración
            self.fecha_fin = self.fecha_inicio + timedelta(days=30)
    
    @api.onchange('partner_id')
    def _onchange_partner_id(self):
        """Actualiza información del cliente"""
        if self.partner_id and self.partner_id.property_payment_term_id:
            self.payment_term_id = self.partner_id.property_payment_term_id
    
    # === MÉTODOS DE VALIDACIÓN ==================================================
    
    @api.constrains('fecha_inicio', 'fecha_fin')
    def _check_fechas(self):
        """Valida que las fechas sean coherentes"""
        for contract in self:
            if contract.fecha_fin and contract.fecha_inicio:
                if contract.fecha_fin <= contract.fecha_inicio:
                    raise ValidationError(
                        'La fecha de finalización debe ser posterior a la fecha de inicio.'
                    )
    
    @api.constrains('total_amount')
    def _check_amounts(self):
        """Valida que los montos sean positivos"""
        for contract in self:
            if contract.total_amount < 0:
                raise ValidationError('El total del contrato no puede ser negativo.')
    
    @api.constrains('servicios_ids')
    def _check_servicios(self):
        """Valida que haya al menos un servicio"""
        for contract in self:
            if not contract.servicios_ids:
                raise ValidationError('El contrato debe tener al menos un servicio.')
    
    # === MÉTODOS DE ACCIÓN ======================================================
    
    def action_send_contract(self):
        """Envía el contrato al cliente"""
        self.ensure_one()
        if self.state != 'draft':
            raise UserError('Solo se pueden enviar contratos en estado borrador.')
        
        # Cambiar estado
        self.state = 'sent'
        
        # Enviar email al cliente
        template = self.env.ref('contract.email_template_contract_sent', False)
        if template:
            template.send_mail(self.id, force_send=True)
        
        return True
    
    def action_confirm_contract(self):
        """Confirma el contrato"""
        self.ensure_one()
        if self.state != 'sent':
            raise UserError('Solo se pueden confirmar contratos enviados.')
        
        # Validar que tenga servicios
        if not self.servicios_ids:
            raise UserError('El contrato debe tener servicios antes de confirmar.')
        
        self.state = 'confirmed'
        return True
    
    def action_start_services(self):
        """Inicia los servicios del contrato"""
        self.ensure_one()
        if self.state != 'confirmed':
            raise UserError('Solo se pueden iniciar servicios de contratos confirmados.')
        
        # Crear orden de venta si no existe
        if not self.sale_order_id:
            self._create_sale_order()
        
        self.state = 'in_progress'
        return True
    
    def action_complete_contract(self):
        """Marca el contrato como completado"""
        self.ensure_one()
        if self.state != 'in_progress':
            raise UserError('Solo se pueden completar contratos en progreso.')
        
        # Validar que esté todo pagado
        if self.pending_amount > 0:
            raise UserError('No se puede completar un contrato con pagos pendientes.')
        
        self.state = 'completed'
        return True
    
    def action_cancel_contract(self):
        """Cancela el contrato"""
        self.ensure_one()
        if self.state in ['completed', 'cancelled']:
            raise UserError('No se pueden cancelar contratos completados o ya cancelados.')
        
        self.state = 'cancelled'
        return True
    
    def action_renew_contract(self):
        """Renueva el contrato"""
        self.ensure_one()
        if self.state != 'completed':
            raise UserError('Solo se pueden renovar contratos completados.')
        
        # Crear nuevo contrato basado en este
        new_contract = self.copy({
            'numero_contrato': _('Nuevo'),
            'state': 'draft',
            'fecha_firma': fields.Date.today(),
            'fecha_inicio': fields.Date.today(),
            'fecha_fin': fields.Date.today() + timedelta(days=30),
        })
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'contract.contract',
            'res_id': new_contract.id,
            'view_mode': 'form',
            'target': 'current',
        }
    
    # === MÉTODOS DE GENERACIÓN DE DOCUMENTOS ===================================
    
    def generate_contract_pdf(self):
        """Genera el PDF del contrato"""
        self.ensure_one()
        
        # Usar el reportengine de Odoo
        report_action = self.env.ref('contract.action_report_contract').report_action(self)
        return report_action
    
    def generate_contract_word(self):
        """Genera el documento Word del contrato"""
        self.ensure_one()
        
        # Implementar generación de Word
        # Esto requeriría una librería adicional como python-docx
        raise UserError('Funcionalidad de generación de Word en desarrollo.')
    
    def print_contract(self):
        """Imprime el contrato"""
        return self.generate_contract_pdf()
    
    def export_contract_data(self):
        """Exporta los datos del contrato"""
        self.ensure_one()
        
        data = {
            'contract': self.read()[0],
            'servicios': [servicio.read()[0] for servicio in self.servicios_ids],
            'anexos': [anexo.read()[0] for anexo in self.anexos_ids],
        }
        
        return {
            'type': 'ir.actions.report',
            'report_type': 'xlsx',
            'data': data,
            'report_name': 'contract.contract_export',
        }
    
    # === MÉTODOS AUXILIARES ====================================================
    
    def _create_sale_order(self):
        """Crea una orden de venta basada en el contrato"""
        self.ensure_one()
        
        sale_order = self.env['sale.order'].create({
            'partner_id': self.partner_id.id,
            'company_id': self.company_id.id,
            'contract_id': self.id,
            'date_order': fields.Datetime.now(),
            'payment_term_id': self.payment_term_id.id,
            'order_line': [(0, 0, {
                'product_id': servicio.product_id.id if servicio.product_id else False,
                'name': servicio.name,
                'product_uom_qty': servicio.cantidad,
                'product_uom': servicio.uom_id.id if servicio.uom_id else False,
                'price_unit': servicio.precio,
                'tax_id': [(6, 0, servicio.tax_ids.ids)] if servicio.tax_ids else False,
            }) for servicio in self.servicios_ids],
        })
        
        self.sale_order_id = sale_order.id
        return sale_order
    
    @api.model
    def _cron_check_expired_contracts(self):
        """Verifica y marca contratos expirados"""
        contracts = self.search([('state', 'in', ['confirmed', 'in_progress'])])
        
        for contract in contracts:
            if contract.is_expired and contract.state != 'expired':
                contract.state = 'expired'
                # Enviar notificación
                contract.message_post(
                    body='El contrato ha expirado.',
                    subject='Contrato Expirado'
                )
    
    def action_view_invoices(self):
        """Ver facturas relacionadas"""
        self.ensure_one()
        if not self.sale_order_id:
            return False
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'tree,form',
            'domain': [('id', 'in', self.sale_order_id.invoice_ids.ids)],
            'name': 'Facturas del Contrato',
        }
    
    def action_view_sale_order(self):
        """Ver orden de venta relacionada"""
        self.ensure_one()
        if not self.sale_order_id:
            return False
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order',
            'res_id': self.sale_order_id.id,
            'view_mode': 'form',
            'target': 'current',
        }
    
    # === MÉTODOS DE PORTAL =====================================================
    
    def _compute_access_url(self):
        super()._compute_access_url()
        for contract in self:
            contract.access_url = '/my/contract/%s' % (contract.id)
    
    @api.model
    def _get_report_base_filename(self):
        """Nombre base para reportes"""
        return 'Contrato %s' % self.numero_contrato
    
    # === SOBRESCRITURA DE MÉTODOS ==============================================
    
    def write(self, vals):
        """Override del método write para validaciones adicionales"""
        # Validar cambios en estado
        if 'state' in vals:
            self._validate_state_change(vals['state'])
        
        return super().write(vals)
    
    def _validate_state_change(self, new_state):
        """Valida cambios de estado"""
        for contract in self:
            old_state = contract.state
            
            # Validaciones de transición de estados
            if old_state == 'draft' and new_state not in ['sent', 'cancelled']:
                raise ValidationError('Desde borrador solo se puede enviar o cancelar.')
            
            if old_state == 'sent' and new_state not in ['confirmed', 'cancelled']:
                raise ValidationError('Desde enviado solo se puede confirmar o cancelar.')
            
            if old_state == 'confirmed' and new_state not in ['in_progress', 'cancelled']:
                raise ValidationError('Desde confirmado solo se puede iniciar o cancelar.')
    
    # === CAMPOS DE AUDITORÍA ===================================================
    
    create_date = fields.Datetime('Fecha de Creación', readonly=True)
    write_date = fields.Datetime('Fecha de Modificación', readonly=True)
    create_uid = fields.Many2one('res.users', 'Creado por', readonly=True)
    write_uid = fields.Many2one('res.users', 'Modificado por', readonly=True)