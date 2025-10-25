# -*- coding: utf-8 -*-
"""
Tests unitarios para cálculos financieros de contratos
"""

from datetime import date, timedelta
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class TestContractFinancialCalculations(TransactionCase):
    """Tests para cálculos financieros de contratos"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        # Crear empresa
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
            'currency_id': self.env.ref('base.USD').id,
        })
        
        # Crear cliente
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
            'company_type': 'person',
        })
        
        # Crear productos de prueba
        self.product1 = self.env['product.product'].create({
            'name': 'Servicio 1',
            'type': 'service',
            'list_price': 100.0,
        })
        
        self.product2 = self.env['product.product'].create({
            'name': 'Servicio 2',
            'type': 'service',
            'list_price': 200.0,
        })
        
        # Crear impuestos
        self.tax_12 = self.env['account.tax'].create({
            'name': 'IVA 12%',
            'amount': 12.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
            'active': True,
        })
        
        self.tax_0 = self.env['account.tax'].create({
            'name': 'IVA 0%',
            'amount': 0.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
            'active': True,
        })
    
    def test_basic_amount_calculation(self):
        """Test cálculo básico de montos"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Básico',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicio sin impuestos
        servicio = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio Básico',
            'cantidad': 1,
            'precio': 1000.0,
            'tax_ids': [(6, 0, [self.tax_0.id])],
        })
        
        contract._compute_amounts()
        
        self.assertEqual(contract.subtotal, 1000.0)
        self.assertEqual(contract.tax_amount, 0.0)
        self.assertEqual(contract.total_amount, 1000.0)
    
    def test_amount_calculation_with_taxes(self):
        """Test cálculo con impuestos"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Impuestos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicio con impuesto del 12%
        servicio = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio con IVA',
            'cantidad': 1,
            'precio': 1000.0,
            'tax_ids': [(6, 0, [self.tax_12.id])],
        })
        
        contract._compute_amounts()
        
        self.assertEqual(contract.subtotal, 1000.0)
        self.assertEqual(contract.tax_amount, 120.0)  # 1000 * 0.12
        self.assertEqual(contract.total_amount, 1120.0)
    
    def test_multiple_services_calculation(self):
        """Test cálculo con múltiples servicios"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Múltiples Servicios',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar varios servicios
        servicios_data = [
            {'name': 'Servicio 1', 'cantidad': 2, 'precio': 100.0},
            {'name': 'Servicio 2', 'cantidad': 1, 'precio': 200.0},
            {'name': 'Servicio 3', 'cantidad': 3, 'precio': 50.0},
        ]
        
        for data in servicios_data:
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'tax_ids': [(6, 0, [self.tax_0.id])],
                **data
            })
        
        contract._compute_amounts()
        
        # Subtotal: 2*100 + 1*200 + 3*50 = 200 + 200 + 150 = 550
        self.assertEqual(contract.subtotal, 550.0)
        self.assertEqual(contract.tax_amount, 0.0)
        self.assertEqual(contract.total_amount, 550.0)
    
    def test_service_subtotal_calculation(self):
        """Test cálculo de subtotal por servicio"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Servicios',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        servicio = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio con Cantidad',
            'cantidad': 5,
            'precio': 100.0,
        })
        
        self.assertEqual(servicio.subtotal, 500.0)  # 5 * 100
    
    def test_service_tax_calculation(self):
        """Test cálculo de impuestos por servicio"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Impuestos Servicio',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        servicio = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio con Impuestos',
            'cantidad': 3,
            'precio': 100.0,
            'tax_ids': [(6, 0, [self.tax_12.id])],
        })
        
        servicio._compute_tax_amount()
        servicio._compute_total()
        
        # Subtotal: 3 * 100 = 300
        # Impuestos: 300 * 0.12 = 36
        # Total: 300 + 36 = 336
        self.assertEqual(servicio.subtotal, 300.0)
        self.assertEqual(servicio.tax_amount, 36.0)
        self.assertEqual(servicio.total, 336.0)
    
    def test_mixed_taxes_calculation(self):
        """Test cálculo con impuestos mixtos"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Impuestos Mixtos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Servicio con impuesto del 12%
        servicio1 = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio con IVA',
            'cantidad': 1,
            'precio': 100.0,
            'tax_ids': [(6, 0, [self.tax_12.id])],
        })
        
        # Servicio sin impuestos
        servicio2 = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio sin IVA',
            'cantidad': 1,
            'precio': 50.0,
            'tax_ids': [(6, 0, [self.tax_0.id])],
        })
        
        contract._compute_amounts()
        
        # Subtotal total: 100 + 50 = 150
        # Impuestos solo del primer servicio: 100 * 0.12 = 12
        self.assertEqual(contract.subtotal, 150.0)
        self.assertEqual(contract.tax_amount, 12.0)
        self.assertEqual(contract.total_amount, 162.0)
    
    def test_negative_amount_validation(self):
        """Test validación de montos negativos"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Validación',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear servicio con precio negativo
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'name': 'Servicio Negativo',
                'cantidad': 1,
                'precio': -100.0,
            })
    
    def test_zero_amount_validation(self):
        """Test validación de monto cero"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Cero',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear servicio con cantidad cero
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'name': 'Servicio Cero',
                'cantidad': 0,
                'precio': 100.0,
            })
    
    def test_paid_amount_calculation(self):
        """Test cálculo de monto pagado"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Pagos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear orden de venta y facturas
        sale_order = self.env['sale.order'].create({
            'partner_id': self.partner.id,
            'contract_id': contract.id,
        })
        
        # Crear línea de venta
        self.env['sale.order.line'].create({
            'order_id': sale_order.id,
            'product_id': self.product1.id,
            'product_uom_qty': 1,
            'price_unit': 1000.0,
        })
        
        # Confirmar venta
        sale_order.action_confirm()
        
        # Crear factura
        invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.partner.id,
            'contract_id': contract.id,
            'invoice_line_ids': [(0, 0, {
                'product_id': self.product1.id,
                'quantity': 1,
                'price_unit': 1000.0,
            })],
        })
        
        # Marcar como pagada
        invoice.action_post()
        payment = self.env['account.payment'].create({
            'partner_id': self.partner.id,
            'amount': 1000.0,
            'payment_type': 'inbound',
        })
        payment.action_post()
        invoice.js_assign_outstanding_line(payment.line_ids[0].id)
        
        contract.sale_order_id = sale_order.id
        contract._compute_paid_amount()
        
        self.assertEqual(contract.paid_amount, 1000.0)
    
    def test_pending_amount_calculation(self):
        """Test cálculo de monto pendiente"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Pendiente',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        contract._compute_amounts()
        contract._compute_paid_amount()
        
        self.assertEqual(contract.pending_amount, 1120.0)  # Total con IVA
        self.assertEqual(contract.paid_amount, 0.0)
    
    def test_payment_terms_handling(self):
        """Test manejo de términos de pago"""
        # Crear término de pago
        payment_term = self.env['account.payment.term'].create({
            'name': 'Pago a 30 días',
            'line_ids': [(0, 0, {
                'value': 'balance',
                'days': 30,
            })],
        })
        
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Términos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'payment_term_id': payment_term.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        self.assertEqual(contract.payment_term_id.id, payment_term.id)
    
    def test_currency_handling(self):
        """Test manejo de monedas"""
        # Crear contrato en USD (moneda por defecto)
        contract_usd = self.env['contract.contract'].create({
            'name': 'Contrato USD',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        self.assertEqual(contract_usd.currency_id, self.env.ref('base.USD'))
        
        # Crear servicio y verificar que usa la moneda del contrato
        servicio = self.env['contract.servicio'].create({
            'contract_id': contract_usd.id,
            'name': 'Servicio USD',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        self.assertEqual(servicio.currency_id, self.env.ref('base.USD'))
    
    def test_bank_account_details_computation(self):
        """Test generación de detalles bancarios"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Bancario',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear cuenta bancaria
        bank = self.env['res.bank'].create({
            'name': 'Banco de Prueba',
        })
        
        bank_account = self.env['res.partner.bank'].create({
            'partner_id': self.company.partner_id.id,
            'bank_id': bank.id,
            'acc_number': '1234567890',
            'account_type': 'checking',
        })
        
        contract._compute_bank_accounts()
        contract._compute_bank_account_details()
        
        self.assertIn('Banco de Prueba', contract.bank_account_details)
        self.assertIn('1234567890', contract.bank_account_details)
        self.assertIn('checking', contract.bank_account_details)
    
    def test_large_amount_calculation(self):
        """Test cálculo con montos grandes"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Monto Grande',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicio con monto grande
        servicio = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio Grande',
            'cantidad': 100,
            'precio': 999999.99,
        })
        
        contract._compute_amounts()
        
        # Subtotal: 100 * 999999.99 = 99999999.00
        # Impuestos: 99999999.00 * 0.12 = 11999999.88
        # Total: 99999999.00 + 11999999.88 = 111999998.88
        
        expected_subtotal = 99999999.00
        expected_tax = 11999999.88
        expected_total = 111999998.88
        
        self.assertAlmostEqual(contract.subtotal, expected_subtotal, places=2)
        self.assertAlmostEqual(contract.tax_amount, expected_tax, places=2)
        self.assertAlmostEqual(contract.total_amount, expected_total, places=2)
    
    def test_decimal_precision_calculation(self):
        """Test precisión decimal en cálculos"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Decimales',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicio con decimales
        servicio = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio Decimales',
            'cantidad': 0.333,
            'precio': 100.333,
        })
        
        contract._compute_amounts()
        
        # Verificar precisión
        self.assertAlmostEqual(contract.subtotal, 33.44, places=2)  # 0.333 * 100.333
        self.assertAlmostEqual(contract.tax_amount, 4.01, places=2)  # 33.44 * 0.12
        self.assertAlmostEqual(contract.total_amount, 37.45, places=2)  # 33.44 + 4.01


class TestContractFinancialConstraints(TransactionCase):
    """Tests para restricciones financieras"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
        })
        
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
        })
    
    def test_negative_total_amount_validation(self):
        """Test validación de total negativo"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Negativo',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Intentar crear servicio que haga el total negativo
        with self.assertRaises(ValidationError):
            # Usar write directamente para simular un caso extremo
            contract.write({'total_amount': -100.0})
    
    def test_contract_without_services_validation(self):
        """Test validación de contrato sin servicios"""
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato Sin Servicios',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })


class TestServiceFinancialOperations(TransactionCase):
    """Tests para operaciones financieras de servicios"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
        })
        
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
        })
        
        self.contract = self.env['contract.contract'].create({
            'name': 'Contrato Operaciones',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear impuesto
        self.tax_12 = self.env['account.tax'].create({
            'name': 'IVA 12%',
            'amount': 12.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
        })
    
    def test_service_included_items_text(self):
        """Test texto de elementos incluidos"""
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio con Incluidos',
            'incluye': """Análisis de datos
Consultoría técnica
Soporte 24/7""",
        })
        
        included_items = servicio.get_included_items_text()
        
        self.assertEqual(len(included_items), 3)
        self.assertIn('Análisis de datos', included_items)
        self.assertIn('Consultoría técnica', included_items)
    
    def test_service_excluded_items_text(self):
        """Test texto de elementos excluidos"""
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio con Excluidos',
            'no_incluye': """Licencias de software
Hardware adicional
Mantenimiento""",
        })
        
        excluded_items = servicio.get_excluded_items_text()
        
        self.assertEqual(len(excluded_items), 3)
        self.assertIn('Licencias de software', excluded_items)
    
    def test_service_default_taxes(self):
        """Test obtención de impuestos por defecto"""
        # Crear varios impuestos
        tax_0 = self.env['account.tax'].create({
            'name': 'IVA 0%',
            'amount': 0.0,
            'type_tax_use': 'sale',
            'active': True,
        })
        
        tax_12 = self.env['account.tax'].create({
            'name': 'IVA 12%',
            'amount': 12.0,
            'type_tax_use': 'sale',
            'active': True,
        })
        
        default_taxes = self.env['contract.servicio'].get_default_taxes()
        
        # Debería obtener el IVA del 12% por defecto
        self.assertIn(tax_12, default_taxes)
    
    def test_service_duplicate_with_financial_data(self):
        """Test duplicación con datos financieros"""
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio Original',
            'cantidad': 2,
            'precio': 100.0,
            'tax_ids': [(6, 0, [self.tax_12.id])],
        })
        
        new_servicio = servicio.action_duplicate()
        duplicated = self.env['contract.servicio'].browse(new_servicio['res_id'])
        
        # Verificar que los datos financieros se copien
        self.assertEqual(duplicated.cantidad, servicio.cantidad)
        self.assertEqual(duplicated.precio, servicio.precio)
        self.assertEqual(len(duplicated.tax_ids), len(servicio.tax_ids))