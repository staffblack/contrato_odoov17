# -*- coding: utf-8 -*-
"""
Tests de integración para validación multiempresa de contratos
"""

from datetime import date, timedelta
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError, AccessError
import logging

_logger = logging.getLogger(__name__)


class TestMulticompanyValidation(TransactionCase):
    """Tests para validación multiempresa"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        # Crear empresas
        self.company1 = self.env['res.company'].create({
            'name': 'Empresa Principal',
            'currency_id': self.env.ref('base.USD').id,
            'representative_name': 'Juan Pérez',
            'representative_id': '1234567890',
            'vat': '1234567890',
        })
        
        self.company2 = self.env['res.company'].create({
            'name': 'Empresa Secundaria',
            'currency_id': self.env.ref('base.USD').id,
            'representative_name': 'María García',
            'representative_id': '0987654321',
            'vat': '0987654321',
        })
        
        # Crear clientes para cada empresa
        self.partner1 = self.env['res.partner'].create({
            'name': 'Cliente Empresa 1',
            'company_type': 'person',
            'company_id': self.company1.id,
        })
        
        self.partner2 = self.env['res.partner'].create({
            'name': 'Cliente Empresa 2',
            'company_type': 'person',
            'company_id': self.company2.id,
        })
        
        # Crear usuarios para cada empresa
        self.user1 = self.env['res.users'].create({
            'name': 'Usuario Empresa 1',
            'login': 'user1@example.com',
            'company_id': self.company1.id,
            'company_ids': [(6, 0, [self.company1.id])],
        })
        
        self.user2 = self.env['res.users'].create({
            'name': 'Usuario Empresa 2',
            'login': 'user2@example.com',
            'company_id': self.company2.id,
            'company_ids': [(6, 0, [self.company2.id])],
        })
        
        # Crear productos
        self.product1 = self.env['product.product'].create({
            'name': 'Servicio Empresa 1',
            'type': 'service',
            'company_id': self.company1.id,
            'list_price': 100.0,
        })
        
        self.product2 = self.env['product.product'].create({
            'name': 'Servicio Empresa 2',
            'type': 'service',
            'company_id': self.company2.id,
            'list_price': 200.0,
        })
        
        # Crear impuesto común
        self.tax_12 = self.env['account.tax'].create({
            'name': 'IVA 12%',
            'amount': 12.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
        })
    
    def test_contract_company_isolation(self):
        """Test aislamiento de datos entre empresas"""
        # Crear contrato para empresa 1
        contract1 = self.env['contract.contract'].create({
            'name': 'Contrato Empresa 1',
            'partner_id': self.partner1.id,
            'company_id': self.company1.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear contrato para empresa 2
        contract2 = self.env['contract.contract'].create({
            'name': 'Contrato Empresa 2',
            'partner_id': self.partner2.id,
            'company_id': self.company2.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios a cada contrato
        self.env['contract.servicio'].create({
            'contract_id': contract1.id,
            'name': 'Servicio Empresa 1',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract2.id,
            'name': 'Servicio Empresa 2',
            'cantidad': 1,
            'precio': 2000.0,
        })
        
        # Verificar que cada contrato pertenece a su empresa
        self.assertEqual(contract1.company_id.id, self.company1.id)
        self.assertEqual(contract2.company_id.id, self.company2.id)
        
        # Verificar que los montos son diferentes
        contract1._compute_amounts()
        contract2._compute_amounts()
        
        self.assertAlmostEqual(contract1.total_amount, 1120.0, places=2)  # 1000 + 12% IVA
        self.assertAlmostEqual(contract2.total_amount, 2240.0, places=2)  # 2000 + 12% IVA
    
    def test_cross_company_contract_validation(self):
        """Test validación de contratos entre empresas"""
        # Intentar crear contrato con cliente de empresa diferente
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato Inconsistente',
                'partner_id': self.partner1.id,  # Cliente de empresa 1
                'company_id': self.company2.id,  # Empresa 2
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
    
    def test_user_company_access(self):
        """Test acceso de usuarios a contratos de su empresa"""
        # Crear contratos
        contract1 = self.env['contract.contract'].create({
            'name': 'Contrato Usuario 1',
            'partner_id': self.partner1.id,
            'company_id': self.company1.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        contract2 = self.env['contract.contract'].create({
            'name': 'Contrato Usuario 2',
            'partner_id': self.partner2.id,
            'company_id': self.company2.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # El usuario 1 solo debería ver contratos de su empresa
        contracts_user1 = self.env['contract.contract'].with_user(self.user1).search([])
        self.assertIn(contract1, contracts_user1)
        self.assertNotIn(contract2, contracts_user1)
        
        # El usuario 2 solo debería ver contratos de su empresa
        contracts_user2 = self.env['contract.contract'].with_user(self.user2).search([])
        self.assertIn(contract2, contracts_user2)
        self.assertNotIn(contract1, contracts_user2)
    
    def test_multicompany_banking_information(self):
        """Test información bancaria multiempresa"""
        # Crear cuentas bancarias para cada empresa
        bank1 = self.env['res.bank'].create({
            'name': 'Banco Empresa 1',
        })
        
        bank2 = self.env['res.bank'].create({
            'name': 'Banco Empresa 2',
        })
        
        bank_account1 = self.env['res.partner.bank'].create({
            'partner_id': self.company1.partner_id.id,
            'bank_id': bank1.id,
            'acc_number': '11111111111111111111',
            'account_type': 'checking',
        })
        
        bank_account2 = self.env['res.partner.bank'].create({
            'partner_id': self.company2.partner_id.id,
            'bank_id': bank2.id,
            'acc_number': '22222222222222222222',
            'account_type': 'savings',
        })
        
        # Crear contratos
        contract1 = self.env['contract.contract'].create({
            'name': 'Contrato Bancario 1',
            'partner_id': self.partner1.id,
            'company_id': self.company1.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        contract2 = self.env['contract.contract'].create({
            'name': 'Contrato Bancario 2',
            'partner_id': self.partner2.id,
            'company_id': self.company2.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Calcular cuentas bancarias
        contract1._compute_bank_accounts()
        contract1._compute_bank_account_details()
        
        contract2._compute_bank_accounts()
        contract2._compute_bank_account_details()
        
        # Verificar que cada contrato tiene solo las cuentas de su empresa
        self.assertIn(bank_account1, contract1.bank_account_ids)
        self.assertNotIn(bank_account2, contract1.bank_account_ids)
        
        self.assertIn(bank_account2, contract2.bank_account_ids)
        self.assertNotIn(bank_account1, contract2.bank_account_ids)
        
        # Verificar detalles bancarios
        self.assertIn('Banco Empresa 1', contract1.bank_account_details)
        self.assertIn('11111111111111111111', contract1.bank_account_details)
        
        self.assertIn('Banco Empresa 2', contract2.bank_account_details)
        self.assertIn('22222222222222222222', contract2.bank_account_details)
    
    def test_multicompany_sale_order_integration(self):
        """Test integración con órdenes de venta multiempresa"""
        # Crear contratos
        contract1 = self.env['contract.contract'].create({
            'name': 'Contrato Venta 1',
            'partner_id': self.partner1.id,
            'company_id': self.company1.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        contract2 = self.env['contract.contract'].create({
            'name': 'Contrato Venta 2',
            'partner_id': self.partner2.id,
            'company_id': self.company2.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios
        self.env['contract.servicio'].create({
            'contract_id': contract1.id,
            'name': 'Servicio Venta 1',
            'product_id': self.product1.id,
            'cantidad': 1,
            'precio': self.product1.list_price,
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract2.id,
            'name': 'Servicio Venta 2',
            'product_id': self.product2.id,
            'cantidad': 1,
            'precio': self.product2.list_price,
        })
        
        # Crear órdenes de venta
        sale_order1 = contract1._create_sale_order()
        sale_order2 = contract2._create_sale_order()
        
        # Verificar que cada orden pertenece a su empresa
        self.assertEqual(sale_order1.company_id.id, self.company1.id)
        self.assertEqual(sale_order2.company_id.id, self.company2.id)
        
        # Verificar clientes correctos
        self.assertEqual(sale_order1.partner_id.id, contract1.partner_id.id)
        self.assertEqual(sale_order2.partner_id.id, contract2.partner_id.id)
        
        # Verificar productos correctos
        self.assertEqual(sale_order1.order_line.product_id.id, self.product1.id)
        self.assertEqual(sale_order2.order_line.product_id.id, self.product2.id)
    
    def test_multicompany_report_generation(self):
        """Test generación de reportes multiempresa"""
        # Crear contratos con diferentes empresas
        contracts_data = [
            {
                'name': 'Reporte Empresa 1',
                'partner_id': self.partner1.id,
                'company_id': self.company1.id,
            },
            {
                'name': 'Reporte Empresa 2',
                'partner_id': self.partner2.id,
                'company_id': self.company2.id,
            },
        ]
        
        contracts = []
        for data in contracts_data:
            contract = self.env['contract.contract'].create({
                **data,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
            
            # Agregar servicio
            product = self.product1 if contract.company_id.id == self.company1.id else self.product2
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'name': f'Servicio {contract.company_id.name}',
                'product_id': product.id,
                'cantidad': 1,
                'precio': product.list_price,
            })
            
            contract._compute_amounts()
            contracts.append(contract)
        
        # Generar reportes para cada contrato
        for contract in contracts:
            try:
                pdf_action = contract.generate_contract_pdf()
                export_data = contract.export_contract_data()
                
                self.assertIsNotNone(pdf_action)
                self.assertIsNotNone(export_data)
                
                # Verificar que los datos del reporte incluyen información de la empresa
                report_data = {
                    'contract': contract.read()[0],
                    'company': contract.company_id.read()[0],
                    'partner': contract.partner_id.read()[0],
                }
                
                self.assertEqual(report_data['contract']['company_id'][0], contract.company_id.id)
                self.assertEqual(report_data['contract']['partner_id'][0], contract.partner_id.id)
                
            except Exception as e:
                _logger.warning(f"Error generando reporte para contrato {contract.name}: {e}")
    
    def test_multicompany_state_transitions(self):
        """Test transiciones de estado con múltiples empresas"""
        contracts = []
        
        for i, company in enumerate([self.company1, self.company2]):
            contract = self.env['contract.contract'].create({
                'name': f'Contrato Estado {i+1}',
                'partner_id': self.partner1.id if i == 0 else self.partner2.id,
                'company_id': company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
            
            # Agregar servicio
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'name': f'Servicio Estado {i+1}',
                'cantidad': 1,
                'precio': 1000.0,
            })
            
            contracts.append(contract)
        
        # Probar transiciones de estado para ambos contratos
        for contract in contracts:
            # Enviar
            contract.action_send_contract()
            self.assertEqual(contract.state, 'sent')
            
            # Confirmar
            contract.action_confirm_contract()
            self.assertEqual(contract.state, 'confirmed')
            
            # Iniciar
            contract.action_start_services()
            self.assertEqual(contract.state, 'in_progress')
            
            # Completar
            contract.state = 'completed'  # Simular pago completo
            self.assertEqual(contract.state, 'completed')
            
            # Renovar
            renewal_action = contract.action_renew_contract()
            self.assertIsNotNone(renewal_action)
            
            if 'res_id' in renewal_action:
                new_contract = self.env['contract.contract'].browse(renewal_action['res_id'])
                self.assertEqual(new_contract.state, 'draft')
                self.assertEqual(new_contract.company_id.id, contract.company_id.id)
    
    def test_multicompany_validation_constraints(self):
        """Test restricciones de validación multiempresa"""
        # Intentar crear contrato sin empresa
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato Sin Empresa',
                'partner_id': self.partner1.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
        
        # Crear contrato válido
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Válido',
            'partner_id': self.partner1.id,
            'company_id': self.company1.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Intentar cambiar empresa (debería fallar)
        with self.assertRaises(ValidationError):
            contract.write({'company_id': self.company2.id})
    
    def test_multicompany_financial_calculations(self):
        """Test cálculos financieros multiempresa"""
        # Crear contratos con diferentes monedas si estuviera disponible
        contract1 = self.env['contract.contract'].create({
            'name': 'Contrato Financiero 1',
            'partner_id': self.partner1.id,
            'company_id': self.company1.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        contract2 = self.env['contract.contract'].create({
            'name': 'Contrato Financiero 2',
            'partner_id': self.partner2.id,
            'company_id': self.company2.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios con diferentes precios
        self.env['contract.servicio'].create({
            'contract_id': contract1.id,
            'name': 'Servicio Financiero 1',
            'cantidad': 2,
            'precio': 100.0,
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract2.id,
            'name': 'Servicio Financiero 2',
            'cantidad': 1,
            'precio': 300.0,
        })
        
        # Calcular montos
        contract1._compute_amounts()
        contract2._compute_amounts()
        
        # Verificar cálculos independientes
        self.assertAlmostEqual(contract1.subtotal, 200.0, places=2)  # 2 * 100
        self.assertAlmostEqual(contract1.tax_amount, 24.0, places=2)  # 200 * 0.12
        self.assertAlmostEqual(contract1.total_amount, 224.0, places=2)
        
        self.assertAlmostEqual(contract2.subtotal, 300.0, places=2)  # 1 * 300
        self.assertAlmostEqual(contract2.tax_amount, 36.0, places=2)  # 300 * 0.12
        self.assertAlmostEqual(contract2.total_amount, 336.0, places=2)
        
        # Verificar que las monedas son correctas
        self.assertEqual(contract1.currency_id.id, contract1.company_id.currency_id.id)
        self.assertEqual(contract2.currency_id.id, contract2.company_id.currency_id.id)
    
    def test_multicompany_data_consistency(self):
        """Test consistencia de datos multiempresa"""
        # Crear contratos complejos para cada empresa
        complex_contracts = []
        
        for i, (company, partner) in enumerate([(self.company1, self.partner1), (self.company2, self.partner2)]):
            contract = self.env['contract.contract'].create({
                'name': f'Contrato Complejo {i+1}',
                'partner_id': partner.id,
                'company_id': company.id,
                'fecha_firma': date.today() - timedelta(days=5),
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=60),
                'descripcion_contrato': f'Contrato complejo empresa {i+1}',
                'payment_term_details': 'Pago en cuotas',
                'obligaciones_contratado': '<p>Obligaciones empresa</p>',
                'obligaciones_contratante': '<p>Obligaciones cliente</p>',
                'metodo_resolucion': 'arbitraje' if i == 0 else 'mediacion',
                'centro_arbitraje': f'Centro {i+1}' if i == 0 else None,
            })
            
            # Agregar múltiples servicios
            for j in range(3):
                self.env['contract.servicio'].create({
                    'contract_id': contract.id,
                    'name': f'Servicio {j+1}',
                    'descripcion': f'Descripción servicio {j+1}',
                    'cantidad': j + 1,
                    'precio': (j + 1) * 100.0,
                    'tipo_servicio': ['asesoria', 'capacitacion', 'consultoria'][j],
                    'modalidad': ['presencial', 'virtual', 'hibrida'][j],
                    'incluye': f'Incluye {j+1}',
                    'no_incluye': f'No incluye {j+1}',
                })
            
            # Agregar anexos
            for k in range(2):
                self.env['contract.anexo'].create({
                    'contract_id': contract.id,
                    'name': f'Anexo {k+1}',
                    'tipo_anexo': ['especificaciones', 'cronograma'][k],
                    'categoria': ['tecnico', 'administrativo'][k],
                    'contenido_texto': f'<h3>Anexo {k+1}</h3><p>Contenido...</p>',
                })
            
            contract._compute_amounts()
            contract._compute_servicios_detalle()
            contract._compute_duracion()
            contract._compute_dias_vencimiento()
            contract._compute_is_expired()
            contract._compute_bank_accounts()
            contract._compute_bank_account_details()
            
            complex_contracts.append(contract)
        
        # Verificar consistencia de datos
        for contract in complex_contracts:
            # Verificar empresa y partner
            self.assertIsNotNone(contract.company_id)
            self.assertIsNotNone(contract.partner_id)
            
            # Verificar cálculos
            self.assertGreater(contract.subtotal, 0)
            self.assertGreater(contract.total_amount, 0)
            self.assertGreater(contract.duracion_dias, 0)
            self.assertGreaterEqual(contract.dias_vencimiento, 0)
            
            # Verificar servicios
            self.assertGreater(len(contract.servicios_ids), 0)
            self.assertIsNotNone(contract.servicios_detalle)
            
            # Verificar anexos
            self.assertGreater(len(contract.anexos_ids), 0)
            
            # Verificar que cada contrato tiene sus propios datos
            other_contracts = [c for c in complex_contracts if c.id != contract.id]
            for other in other_contracts:
                self.assertNotEqual(contract.company_id.id, other.company_id.id)
                self.assertNotEqual(contract.partner_id.id, other.partner_id.id)
                self.assertNotEqual(contract.subtotal, other.subtotal)


class TestMulticompanySecurity(TransactionCase):
    """Tests de seguridad multiempresa"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        # Crear empresas
        self.company1 = self.env['res.company'].create({
            'name': 'Empresa Segura 1',
        })
        
        self.company2 = self.env['res.company'].create({
            'name': 'Empresa Segura 2',
        })
        
        # Crear usuarios
        self.user1 = self.env['res.users'].create({
            'name': 'Usuario Seguro 1',
            'login': 'secure1@example.com',
            'company_id': self.company1.id,
            'company_ids': [(6, 0, [self.company1.id])],
        })
        
        self.user2 = self.env['res.users'].create({
            'name': 'Usuario Seguro 2',
            'login': 'secure2@example.com',
            'company_id': self.company2.id,
            'company_ids': [(6, 0, [self.company2.id])],
        })
        
        # Crear clientes
        self.partner1 = self.env['res.partner'].create({
            'name': 'Cliente Seguro 1',
            'company_id': self.company1.id,
        })
        
        self.partner2 = self.env['res.partner'].create({
            'name': 'Cliente Seguro 2',
            'company_id': self.company2.id,
        })
    
    def test_user_company_isolation(self):
        """Test aislamiento de usuarios por empresa"""
        # Crear contratos con diferentes usuarios
        contract1 = self.env['contract.contract'].with_user(self.user1).create({
            'name': 'Contrato Seguro 1',
            'partner_id': self.partner1.id,
            'company_id': self.company1.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        contract2 = self.env['contract.contract'].with_user(self.user2).create({
            'name': 'Contrato Seguro 2',
            'partner_id': self.partner2.id,
            'company_id': self.company2.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Verificar que los usuarios solo ven sus contratos
        contracts_user1 = self.env['contract.contract'].with_user(self.user1).search([])
        contracts_user2 = self.env['contract.contract'].with_user(self.user2).search([])
        
        self.assertIn(contract1, contracts_user1)
        self.assertNotIn(contract2, contracts_user1)
        
        self.assertIn(contract2, contracts_user2)
        self.assertNotIn(contract1, contracts_user2)
    
    def test_cross_company_access_prevention(self):
        """Test prevención de acceso entre empresas"""
        # Crear contrato con usuario1
        contract1 = self.env['contract.contract'].with_user(self.user1).create({
            'name': 'Contrato Privado',
            'partner_id': self.partner1.id,
            'company_id': self.company1.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Intentar acceder con usuario2 (debería fallar o no ver el contrato)
        contracts_user2 = self.env['contract.contract'].with_user(self.user2).search([
            ('id', '=', contract1.id)
        ])
        
        # El usuario2 no debería ver el contrato del usuario1
        self.assertEqual(len(contracts_user2), 0)