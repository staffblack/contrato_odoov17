# -*- coding: utf-8 -*-
"""
Tests unitarios para modelos de datos de contratos
"""

from datetime import date, timedelta
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError


class TestContractModel(TransactionCase):
    """Tests para el modelo Contract"""
    
    def setUp(self):
        """Configuración inicial para las pruebas"""
        super().setUp()
        
        # Crear datos de prueba
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
            'vat': '1234567890',
        })
        
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
            'company_type': 'person',
            'is_company': False,
        })
        
        self.product = self.env['product.product'].create({
            'name': 'Servicio de Prueba',
            'type': 'service',
            'list_price': 100.0,
        })
    
    def test_contract_creation(self):
        """Test creación básica de contrato"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato de Prueba',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        self.assertTrue(contract.id)
        self.assertEqual(contract.state, 'draft')
        self.assertEqual(contract.numero_contrato, 'Nuevo')
    
    def test_contract_sequence_generation(self):
        """Test generación automática de número de contrato"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Secuencia',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # El número debe generarse automáticamente
        self.assertNotEqual(contract.numero_contrato, 'Nuevo')
        self.assertIsNotNone(contract.numero_contrato)
    
    def test_contract_unique_number(self):
        """Test unicidad del número de contrato"""
        # Crear primer contrato
        contract1 = self.env['contract.contract'].create({
            'name': 'Primer Contrato',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'numero_contrato': 'CONT-001',
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Intentar crear segundo contrato con mismo número
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Segundo Contrato',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'numero_contrato': 'CONT-001',
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
    
    def test_contract_dates_validation(self):
        """Test validación de fechas"""
        # Test fecha fin anterior a fecha inicio
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato con Fechas Inválidas',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() - timedelta(days=1),
            })
    
    def test_contract_required_fields(self):
        """Test campos requeridos"""
        # Test sin cliente
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato sin Cliente',
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
    
    def test_contract_amounts_computation(self):
        """Test cálculos de montos"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Montos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio 1',
            'cantidad': 2,
            'precio': 100.0,
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio 2',
            'cantidad': 1,
            'precio': 50.0,
        })
        
        # Recalcular
        contract._compute_amounts()
        
        self.assertEqual(contract.subtotal, 250.0)  # 2*100 + 1*50
        self.assertEqual(contract.tax_amount, 30.0)  # 250 * 0.12
        self.assertEqual(contract.total_amount, 280.0)  # 250 + 30
    
    def test_contract_duration_computation(self):
        """Test cálculo de duración"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato de Duración',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=15),
        })
        
        self.assertEqual(contract.duracion_dias, 15)
    
    def test_contract_expiration_computation(self):
        """Test cálculo de expiración"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato de Expiración',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() - timedelta(days=1),
        })
        
        self.assertTrue(contract.is_expired)
        self.assertTrue(contract.dias_vencimiento < 0)
    
    def test_contract_state_transitions(self):
        """Test transiciones de estado"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Transiciones',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicio para poder confirmar
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio requerido',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        # Enviar contrato
        contract.action_send_contract()
        self.assertEqual(contract.state, 'sent')
        
        # Confirmar contrato
        contract.action_confirm_contract()
        self.assertEqual(contract.state, 'confirmed')
        
        # Iniciar servicios
        contract.action_start_services()
        self.assertEqual(contract.state, 'in_progress')
        
        # Completar contrato
        contract.action_complete_contract()
        self.assertEqual(contract.state, 'completed')
    
    def test_contract_invalid_state_transitions(self):
        """Test transiciones de estado inválidas"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Estados Inválidos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Intentar completar sin servicios
        with self.assertRaises(ValidationError):
            contract.action_complete_contract()
    
    def test_contract_bank_accounts_computation(self):
        """Test cálculo de cuentas bancarias"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato con Cuentas Bancarias',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Crear cuenta bancaria para la empresa
        bank = self.env['res.partner.bank'].create({
            'partner_id': self.company.partner_id.id,
            'bank_id': self.env['res.bank'].create({
                'name': 'Banco de Prueba'
            }).id,
            'acc_number': '1234567890',
        })
        
        contract._compute_bank_accounts()
        
        self.assertIn(bank, contract.bank_account_ids)


class TestContractServicioModel(TransactionCase):
    """Tests para el modelo ContractServicio"""
    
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
            'name': 'Contrato para Servicios',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
    
    def test_servicio_creation(self):
        """Test creación básica de servicio"""
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio de Prueba',
            'cantidad': 5,
            'precio': 100.0,
        })
        
        self.assertTrue(servicio.id)
        self.assertEqual(servicio.cantidad, 5)
        self.assertEqual(servicio.precio, 100.0)
    
    def test_servicio_subtotal_computation(self):
        """Test cálculo de subtotal"""
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio con Subtotal',
            'cantidad': 3,
            'precio': 50.0,
        })
        
        self.assertEqual(servicio.subtotal, 150.0)  # 3 * 50
    
    def test_servicio_taxes_computation(self):
        """Test cálculo de impuestos"""
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio con Impuestos',
            'cantidad': 2,
            'precio': 100.0,
        })
        
        # Crear impuesto del 12%
        tax = self.env['account.tax'].create({
            'name': 'IVA 12%',
            'amount': 12.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
        })
        
        servicio.tax_ids = [(6, 0, [tax.id])]
        servicio._compute_tax_amount()
        
        self.assertEqual(servicio.tax_amount, 24.0)  # 200 * 0.12
        self.assertEqual(servicio.total, 224.0)  # 200 + 24
    
    def test_servicio_product_onchange(self):
        """Test onchange de producto"""
        product = self.env['product.product'].create({
            'name': 'Producto Servicio',
            'type': 'service',
            'list_price': 75.0,
        })
        
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
        })
        
        servicio.product_id = product
        servicio._onchange_product_id()
        
        self.assertEqual(servicio.name, 'Producto Servicio')
        self.assertEqual(servicio.precio, 75.0)
    
    def test_servicio_negative_values_validation(self):
        """Test validación de valores negativos"""
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio con Cantidad Negativa',
                'cantidad': -1,
                'precio': 100.0,
            })
        
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio con Precio Negativo',
                'cantidad': 1,
                'precio': -100.0,
            })
    
    def test_servicio_duplicate(self):
        """Test duplicación de servicio"""
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio Original',
            'cantidad': 2,
            'precio': 50.0,
        })
        
        new_servicio = servicio.action_duplicate()
        
        self.assertIsNotNone(new_servicio.get('res_id'))
        duplicated = self.env['contract.servicio'].browse(new_servicio['res_id'])
        
        self.assertIn('(Copia)', duplicated.name)
        self.assertEqual(duplicated.cantidad, servicio.cantidad)
        self.assertEqual(duplicated.precio, servicio.precio)


class TestContractAnexoModel(TransactionCase):
    """Tests para el modelo ContractAnexo"""
    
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
            'name': 'Contrato para Anexos',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
    
    def test_anexo_creation(self):
        """Test creación básica de anexo"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo de Prueba',
            'tipo_anexo': 'especificaciones',
        })
        
        self.assertTrue(anexo.id)
        self.assertEqual(anexo.tipo_anexo, 'especificaciones')
        self.assertEqual(anexo.state, 'draft')
    
    def test_anexo_unique_name_per_contract(self):
        """Test unicidad de nombre de anexo por contrato"""
        # Crear primer anexo
        self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo Duplicado',
            'tipo_anexo': 'especificaciones',
        })
        
        # Intentar crear segundo anexo con mismo nombre
        with self.assertRaises(ValidationError):
            self.env['contract.anexo'].create({
                'contract_id': self.contract.id,
                'name': 'Anexo Duplicado',
                'tipo_anexo': 'cronograma',
            })
    
    def test_anexo_approval_workflow(self):
        """Test flujo de aprobación de anexos"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo para Aprobación',
            'tipo_anexo': 'especificaciones',
        })
        
        # Enviar para revisión
        anexo.action_send_for_review()
        self.assertEqual(anexo.state, 'review')
        
        # Aprobar
        anexo.action_approve()
        self.assertEqual(anexo.state, 'approved')
        self.assertTrue(anexo.approved)
        self.assertEqual(anexo.approved_by, self.env.user)
        self.assertIsNotNone(anexo.approved_date)
    
    def test_anexo_rejection_workflow(self):
        """Test flujo de rechazo de anexos"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo para Rechazo',
            'tipo_anexo': 'especificaciones',
        })
        
        # Enviar para revisión y rechazar
        anexo.action_send_for_review()
        anexo.action_reject()
        
        self.assertEqual(anexo.state, 'rejected')
        self.assertFalse(anexo.approved)
    
    def test_anexo_content_onchange(self):
        """Test contenido automático por tipo"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
        })
        
        anexo.tipo_anexo = 'especificaciones'
        anexo._onchange_tipo_anexo()
        
        self.assertIsNotNone(anexo.descripcion)
        self.assertIn('Especificaciones', anexo.descripcion)
    
    def test_anexo_overdue_computation(self):
        """Test cálculo de vencimientos"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo Vencido',
            'tipo_anexo': 'especificaciones',
            'fecha_entrega': date.today() - timedelta(days=1),
        })
        
        self.assertTrue(anexo.is_overdue)
    
    def test_anexo_dates_validation(self):
        """Test validación de fechas"""
        with self.assertRaises(ValidationError):
            self.env['contract.anexo'].create({
                'contract_id': self.contract.id,
                'name': 'Anexo con Fechas Inválidas',
                'tipo_anexo': 'especificaciones',
                'fecha_entrega': date.today(),
                'fecha_aprobacion': date.today() - timedelta(days=1),
            })
    
    def test_anexo_duplicate(self):
        """Test duplicación de anexo"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo Original',
            'tipo_anexo': 'especificaciones',
        })
        
        new_anexo = anexo.action_duplicate()
        
        self.assertIsNotNone(new_anexo.get('res_id'))
        duplicated = self.env['contract.anexo'].browse(new_anexo['res_id'])
        
        self.assertIn('(Copia)', duplicated.name)
        self.assertEqual(duplicated.state, 'draft')
        self.assertFalse(duplicated.approved)
    
    def test_anexo_required_fields_by_type(self):
        """Test campos requeridos por tipo"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo Campos Requeridos',
            'tipo_anexo': 'especificaciones',
        })
        
        required_fields = anexo.get_required_fields()
        
        self.assertIn('name', required_fields)
        self.assertIn('contenido_texto', required_fields)
    
    def test_anexo_validity_for_contract(self):
        """Test validez de anexo para contrato"""
        # Anexo no requerido
        anexo_optional = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo Opcional',
            'tipo_anexo': 'especificaciones',
            'required': False,
        })
        
        self.assertTrue(anexo_optional.is_valid_for_contract())
        
        # Anexo requerido no aprobado
        anexo_required = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo Requerido',
            'tipo_anexo': 'especificaciones',
            'required': True,
            'approved': False,
        })
        
        self.assertFalse(anexo_required.is_valid_for_contract())
    
    def test_anexo_template_content(self):
        """Test contenido de plantillas"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo Plantilla',
            'tipo_anexo': 'especificaciones',
            'contenido_plantilla': True,
        })
        
        template_content = anexo.get_template_content()
        
        self.assertIsNotNone(template_content)