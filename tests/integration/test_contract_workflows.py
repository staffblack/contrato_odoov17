# -*- coding: utf-8 -*-
"""
Tests de integración para flujos de trabajo de contratos
"""

from datetime import date, timedelta
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError, UserError
import logging

_logger = logging.getLogger(__name__)


class TestContractWorkflows(TransactionCase):
    """Tests de integración para flujos de trabajo de contratos"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        # Crear empresa y datos base
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
            'currency_id': self.env.ref('base.USD').id,
        })
        
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
            'company_type': 'person',
        })
        
        # Crear productos y servicios
        self.product1 = self.env['product.product'].create({
            'name': 'Servicio de Consultoría',
            'type': 'service',
            'list_price': 100.0,
        })
        
        self.product2 = self.env['product.product'].create({
            'name': 'Servicio de Capacitación',
            'type': 'service',
            'list_price': 200.0,
        })
        
        # Crear impuestos
        self.tax_12 = self.env['account.tax'].create({
            'name': 'IVA 12%',
            'amount': 12.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
        })
    
    def test_complete_contract_lifecycle(self):
        """Test ciclo completo de vida de un contrato"""
        # === FASE 1: CREACIÓN ===
        contract = self.env['contract.contract'].create({
            'name': 'Contrato de Consultoría Integral',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_firma': date.today(),
            'fecha_inicio': date.today() + timedelta(days=1),
            'fecha_fin': date.today() + timedelta(days=90),
            'payment_term_details': 'Pago en tres cuotas de 33.33% cada una',
        })
        
        # Verificar estado inicial
        self.assertEqual(contract.state, 'draft')
        self.assertEqual(contract.numero_contrato, 'Nuevo')
        
        # === FASE 2: AGREGAR SERVICIOS ===
        servicios_data = [
            {
                'name': 'Análisis Inicial',
                'descripcion': 'Análisis de requerimientos y diagnóstico',
                'cantidad': 1,
                'precio': 1000.0,
                'tipo_servicio': 'asesoria',
                'modalidad': 'presencial',
                'tax_ids': [(6, 0, [self.tax_12.id])]
            },
            {
                'name': 'Desarrollo de Solución',
                'descripcion': 'Desarrollo de la solución propuesta',
                'cantidad': 40,
                'precio': 50.0,
                'tipo_servicio': 'desarrollo',
                'modalidad': 'hibrida',
                'tax_ids': [(6, 0, [self.tax_12.id])]
            },
            {
                'name': 'Capacitación',
                'descripcion': 'Capacitación al equipo de trabajo',
                'cantidad': 2,
                'precio': 300.0,
                'tipo_servicio': 'capacitacion',
                'modalidad': 'presencial',
                'tax_ids': [(6, 0, [self.tax_12.id])]
            }
        ]
        
        servicios = []
        for data in servicios_data:
            servicio = self.env['contract.servicio'].create({
                'contract_id': contract.id,
                **data
            })
            servicios.append(servicio)
        
        # Verificar cálculos
        contract._compute_amounts()
        expected_subtotal = 1000.0 + (40 * 50.0) + (2 * 300.0)  # 1000 + 2000 + 600 = 3600
        expected_tax = expected_subtotal * 0.12  # 432
        expected_total = expected_subtotal + expected_tax  # 4032
        
        self.assertAlmostEqual(contract.subtotal, expected_subtotal, places=2)
        self.assertAlmostEqual(contract.tax_amount, expected_tax, places=2)
        self.assertAlmostEqual(contract.total_amount, expected_total, places=2)
        
        # === FASE 3: AGREGAR ANEXOS ===
        anexos_data = [
            {
                'name': 'Especificaciones Técnicas',
                'tipo_anexo': 'especificaciones',
                'required': True,
                'categoria': 'tecnico',
                'contenido_texto': '<h3>Especificaciones del Sistema</h3>'
            },
            {
                'name': 'Cronograma del Proyecto',
                'tipo_anexo': 'cronograma',
                'required': True,
                'categoria': 'administrativo',
            },
            {
                'name': 'Presupuesto Detallado',
                'tipo_anexo': 'presupuesto',
                'required': True,
                'categoria': 'financiero',
            }
        ]
        
        anexos = []
        for data in anexos_data:
            anexo = self.env['contract.anexo'].create({
                'contract_id': contract.id,
                **data
            })
            anexos.append(anexo)
        
        # Verificar anexos
        self.assertEqual(len(contract.anexos_ids), 3)
        
        # === FASE 4: ENVIAR CONTRATO ===
        contract.action_send_contract()
        self.assertEqual(contract.state, 'sent')
        
        # Verificar que no se puede modificar el contrato en estado sent
        with self.assertRaises(UserError):
            contract.name = 'Nombre Modificado'
        
        # === FASE 5: CONFIRMAR CONTRATO ===
        contract.action_confirm_contract()
        self.assertEqual(contract.state, 'confirmed')
        
        # Aprobar anexos requeridos
        for anexo in anexos[:2]:  # Solo los primeros 2
            anexo.action_send_for_review()
            anexo.action_approve()
            self.assertEqual(anexo.state, 'approved')
        
        # === FASE 6: INICIAR SERVICIOS ===
        # Crear orden de venta
        sale_order = contract._create_sale_order()
        self.assertIsNotNone(sale_order)
        self.assertEqual(contract.sale_order_id.id, sale_order.id)
        
        contract.action_start_services()
        self.assertEqual(contract.state, 'in_progress')
        
        # Verificar que la orden de venta tiene las líneas correctas
        self.assertEqual(len(contract.sale_order_id.order_line), 3)
        
        # === FASE 7: GESTIÓN DE FACTURAS ===
        # Confirmar orden de venta
        contract.sale_order_id.action_confirm()
        
        # Crear factura
        invoice_wizard = self.env['account.move.reversal'].with_context({
            'active_ids': contract.sale_order_id.invoice_ids.ids,
            'active_id': contract.sale_order_id.invoice_ids.id,
        }).create({
            'refund_method': 'modify',
        })
        
        # === FASE 8: COMPLETAR CONTRATO ===
        # Simular pago completo
        contract._compute_paid_amount()
        contract._compute_pending_amount()
        
        # Como no hay pagos reales, marcar como completado manualmente para el test
        contract.state = 'completed'
        
        # Verificar que se puede renovar
        renewal_action = contract.action_renew_contract()
        self.assertIsNotNone(renewal_action)
        
        if 'res_id' in renewal_action:
            new_contract = self.env['contract.contract'].browse(renewal_action['res_id'])
            self.assertEqual(new_contract.state, 'draft')
            self.assertIn('(Copia)', new_contract.name)
    
    def test_contract_workflow_with_payment_progression(self):
        """Test flujo con progresión de pagos"""
        # Crear contrato
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Pagos Progresivos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=60),
        })
        
        # Agregar servicio
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio a Plazos',
            'cantidad': 1,
            'precio': 3000.0,
        })
        
        contract._compute_amounts()
        
        # Avanzar workflow
        contract.action_send_contract()
        contract.action_confirm_contract()
        contract.action_start_services()
        
        # Crear orden de venta y confirmar
        sale_order = contract._create_sale_order()
        sale_order.action_confirm()
        
        # Crear factura por un tercio del total
        invoice1 = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.partner.id,
            'invoice_line_ids': [(0, 0, {
                'product_id': self.product1.id,
                'quantity': 1,
                'price_unit': 1000.0,  # Un tercio
            })],
        })
        invoice1.action_post()
        
        # Simular pago parcial
        contract.sale_order_id.invoice_ids = invoice1
        contract._compute_paid_amount()
        contract._compute_pending_amount()
        
        # Verificar montos
        expected_paid = 1120.0  # 1000 + 12% IVA
        self.assertAlmostEqual(contract.paid_amount, expected_paid, places=2)
        
        # No se debería poder completar con pagos pendientes
        with self.assertRaises(UserError):
            contract.action_complete_contract()
        
        # Crear factura por el resto
        invoice2 = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.partner.id,
            'invoice_line_ids': [(0, 0, {
                'product_id': self.product1.id,
                'quantity': 1,
                'price_unit': 2240.0,  # El resto
            })],
        })
        invoice2.action_post()
        
        # Marcar como pagada la segunda factura
        payment = self.env['account.payment'].create({
            'partner_id': self.partner.id,
            'amount': 2240.0,
            'payment_type': 'inbound',
        })
        payment.action_post()
        invoice2.js_assign_outstanding_line(payment.line_ids[0].id)
        
        contract._compute_paid_amount()
        contract._compute_pending_amount()
        
        # Ahora sí se debería poder completar
        contract.action_complete_contract()
        self.assertEqual(contract.state, 'completed')
    
    def test_contract_cancellation_workflow(self):
        """Test flujo de cancelación de contratos"""
        # Crear contrato
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Cancelar',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        # Cancelar desde estado borrador
        contract.action_cancel_contract()
        self.assertEqual(contract.state, 'cancelled')
        
        # Crear nuevo contrato para cancelar desde sent
        contract2 = self.env['contract.contract'].create({
            'name': 'Contrato desde Sent',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract2.id,
            'name': 'Servicio 2',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        contract2.action_send_contract()
        contract2.action_cancel_contract()
        self.assertEqual(contract2.state, 'cancelled')
        
        # Crear contrato para cancelar desde confirmado
        contract3 = self.env['contract.contract'].create({
            'name': 'Contrato desde Confirmado',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract3.id,
            'name': 'Servicio 3',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        contract3.action_send_contract()
        contract3.action_confirm_contract()
        contract3.action_cancel_contract()
        self.assertEqual(contract3.state, 'cancelled')
        
        # Intentar cancelar desde completado (debería fallar)
        contract4 = self.env['contract.contract'].create({
            'name': 'Contrato Completado',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today() - timedelta(days=60),
            'fecha_fin': date.today() - timedelta(days=30),
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract4.id,
            'name': 'Servicio 4',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        contract4.action_send_contract()
        contract4.action_confirm_contract()
        contract4.action_start_services()
        contract4.state = 'completed'
        
        with self.assertRaises(UserError):
            contract4.action_cancel_contract()
    
    def test_contract_anexos_workflow(self):
        """Test flujo de anexos"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Anexos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear anexos en diferentes estados
        anexo1 = self.env['contract.anexo'].create({
            'contract_id': contract.id,
            'name': 'Especificaciones Técnicas',
            'tipo_anexo': 'especificaciones',
            'required': True,
        })
        
        anexo2 = self.env['contract.anexo'].create({
            'contract_id': contract.id,
            'name': 'Cronograma',
            'tipo_anexo': 'cronograma',
            'required': True,
        })
        
        anexo3 = self.env['contract.anexo'].create({
            'contract_id': contract.id,
            'name': 'Referencias',
            'tipo_anexo': 'referencias',
            'required': False,
        })
        
        # === Flujo de aprobación ===
        # Anexo 1: Enviar para revisión y aprobar
        anexo1.action_send_for_review()
        self.assertEqual(anexo1.state, 'review')
        
        anexo1.action_approve()
        self.assertEqual(anexo1.state, 'approved')
        self.assertTrue(anexo1.approved)
        self.assertEqual(anexo1.approved_by, self.env.user)
        
        # Anexo 2: Enviar para revisión y rechazar
        anexo2.action_send_for_review()
        anexo2.action_reject()
        self.assertEqual(anexo2.state, 'rejected')
        self.assertFalse(anexo2.approved)
        
        # Reenviar anexo 2 para revisión
        anexo2.action_send_for_review()
        anexo2.action_approve()
        self.assertEqual(anexo2.state, 'approved')
        
        # Anexo 3: Se mantiene en borrador (no requerido)
        self.assertEqual(anexo3.state, 'draft')
        
        # Verificar validez para contrato
        self.assertTrue(anexo1.is_valid_for_contract())
        self.assertTrue(anexo2.is_valid_for_contract())
        self.assertTrue(anexo3.is_valid_for_contract())
    
    def test_contract_duplicate_workflow(self):
        """Test flujo de duplicación"""
        # Crear contrato con servicios y anexos
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Original',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios
        servicio1 = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio Original',
            'cantidad': 2,
            'precio': 100.0,
        })
        
        servicio2 = self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio Adicional',
            'cantidad': 1,
            'precio': 200.0,
        })
        
        # Agregar anexo
        anexo = self.env['contract.anexo'].create({
            'contract_id': contract.id,
            'name': 'Anexo Original',
            'tipo_anexo': 'especificaciones',
        })
        
        # Duplicar contrato
        new_contract = contract.copy({
            'name': 'Contrato Copia',
            'numero_contrato': 'Nuevo',
            'state': 'draft',
        })
        
        self.assertIn('(Copia)', new_contract.name)
        self.assertEqual(new_contract.state, 'draft')
        self.assertEqual(new_contract.numero_contrato, 'Nuevo')
        
        # Verificar que los servicios se copiaron
        new_servicios = self.env['contract.servicio'].search([
            ('contract_id', '=', new_contract.id)
        ])
        self.assertEqual(len(new_servicios), 2)
        
        # Verificar que los anexos se copiaron
        new_anexos = self.env['contract.anexo'].search([
            ('contract_id', '=', new_contract.id)
        ])
        self.assertEqual(len(new_anexos), 1)
        self.assertIn('(Copia)', new_anexos.name)
    
    def test_contract_expiration_workflow(self):
        """Test flujo de expiración de contratos"""
        # Crear contrato que expire pronto
        contract = self.env['contract.contract'].create({
            'name': 'Contrato que Expira',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today() - timedelta(days=30),
            'fecha_fin': date.today() - timedelta(days=1),  # Ya expiró
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio Expirado',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        # Verificar cálculos de expiración
        self.assertTrue(contract.is_expired)
        self.assertTrue(contract.dias_vencimiento < 0)
        
        # Ejecutar cron job de verificación de expirados
        self.env['contract.contract']._cron_check_expired_contracts()
        
        # Recargar contrato
        contract.refresh()
        self.assertEqual(contract.state, 'expired')
        
        # Crear contrato próximo a expirar
        future_contract = self.env['contract.contract'].create({
            'name': 'Contrato Próximo a Expirar',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today() - timedelta(days=29),
            'fecha_fin': date.today() + timedelta(days=1),  # Expira mañana
        })
        
        self.env['contract.servicio'].create({
            'contract_id': future_contract.id,
            'name': 'Servicio Vigente',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        # Verificar que no está expirado
        self.assertFalse(future_contract.is_expired)
        self.assertTrue(future_contract.dias_vencimiento >= 0)
    
    def test_contract_sale_order_integration(self):
        """Test integración con órdenes de venta"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Venta',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio para Venta',
            'product_id': self.product1.id,
            'cantidad': 1,
            'precio': self.product1.list_price,
        })
        
        # Crear orden de venta
        sale_order = contract._create_sale_order()
        
        self.assertIsNotNone(sale_order)
        self.assertEqual(contract.sale_order_id.id, sale_order.id)
        self.assertEqual(sale_order.partner_id.id, contract.partner_id.id)
        self.assertEqual(sale_order.company_id.id, contract.company_id.id)
        
        # Verificar líneas de venta
        self.assertEqual(len(sale_order.order_line), 1)
        order_line = sale_order.order_line[0]
        self.assertEqual(order_line.product_id.id, self.product1.id)
        self.assertEqual(order_line.product_uom_qty, 1)
        self.assertEqual(order_line.price_unit, self.product1.list_price)
        
        # Confirmar orden de venta
        sale_order.action_confirm()
        
        # Verificar que se pueden ver las facturas relacionadas
        invoices = contract.action_view_invoices()
        self.assertIsNotNone(invoices)
    
    def test_contract_banking_integration(self):
        """Test integración con información bancaria"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Bancario',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear cuenta bancaria
        bank = self.env['res.bank'].create({
            'name': 'Banco del Ecuador',
        })
        
        bank_account = self.env['res.partner.bank'].create({
            'partner_id': self.company.partner_id.id,
            'bank_id': bank.id,
            'acc_number': '12345678901234567890',
            'account_type': 'checking',
            'acc_holder_name': self.company.name,
        })
        
        # Recalcular cuentas bancarias
        contract._compute_bank_accounts()
        contract._compute_bank_account_details()
        
        # Verificar que se asoció la cuenta
        self.assertIn(bank_account, contract.bank_account_ids)
        
        # Verificar detalles bancarios
        self.assertIn('Banco del Ecuador', contract.bank_account_details)
        self.assertIn('12345678901234567890', contract.bank_account_details)
        self.assertIn('checking', contract.bank_account_details)
        
        # Crear otra cuenta
        bank2 = self.env['res.bank'].create({
            'name': 'Banco Internacional',
        })
        
        bank_account2 = self.env['res.partner.bank'].create({
            'partner_id': self.company.partner_id.id,
            'bank_id': bank2.id,
            'acc_number': '09876543210987654321',
            'account_type': 'savings',
            'acc_holder_name': self.company.name,
        })
        
        # Recalcular
        contract._compute_bank_accounts()
        contract._compute_bank_account_details()
        
        # Verificar que ambas cuentas aparecen
        self.assertEqual(len(contract.bank_account_ids), 2)
        self.assertIn('Banco del Ecuador', contract.bank_account_details)
        self.assertIn('Banco Internacional', contract.bank_account_details)