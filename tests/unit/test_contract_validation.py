# -*- coding: utf-8 -*-
"""
Tests unitarios para validaciones de contratos
"""

from datetime import date, timedelta
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError, UserError
import logging

_logger = logging.getLogger(__name__)


class TestContractValidation(TransactionCase):
    """Tests para validaciones del modelo Contract"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
        })
        
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
        })
        
        self.user = self.env['res.users'].create({
            'name': 'Usuario de Prueba',
            'login': 'test@example.com',
        })
    
    def test_required_fields_validation(self):
        """Test validación de campos requeridos"""
        # Test sin nombre
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
        
        # Test sin cliente
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato sin Cliente',
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
        
        # Test sin empresa
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato sin Empresa',
                'partner_id': self.partner.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
        
        # Test sin fecha inicio
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato sin Fecha Inicio',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_fin': date.today() + timedelta(days=30),
            })
        
        # Test sin fecha fin
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato sin Fecha Fin',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
            })
    
    def test_dates_validation(self):
        """Test validación de fechas"""
        # Test fecha fin igual a fecha inicio
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato Fechas Iguales',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today(),
            })
        
        # Test fecha fin anterior a fecha inicio
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato Fecha Fin Anterior',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() - timedelta(days=1),
            })
        
        # Test fecha inicio futura (debería estar permitido)
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Fecha Futura',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today() + timedelta(days=30),
            'fecha_fin': date.today() + timedelta(days=60),
        })
        self.assertTrue(contract.id)
    
    def test_amount_validation(self):
        """Test validación de montos"""
        # Crear contrato base
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Validación',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Test total negativo (debería fallar en el constraint)
        with self.assertRaises(ValidationError):
            contract.write({'total_amount': -100.0})
    
    def test_servicios_validation(self):
        """Test validación de servicios"""
        # Test contrato sin servicios
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Contrato Sin Servicios',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
    
    def test_state_transition_validation(self):
        """Test validación de transiciones de estado"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Estados',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicio para poder cambiar estado
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio requerido',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        # Test transiciones válidas
        contract.action_send_contract()
        self.assertEqual(contract.state, 'sent')
        
        contract.action_confirm_contract()
        self.assertEqual(contract.state, 'confirmed')
        
        # Test transiciones inválidas desde borrador
        with self.assertRaises(UserError):
            contract.action_confirm_contract()  # Ya no está en sent
        
        # Test transiciones inválidas desde confirmado
        with self.assertRaises(UserError):
            contract.action_send_contract()  # No se puede volver a enviar
        
        # Test transiciones inválidas desde en progreso
        contract.action_start_services()
        with self.assertRaises(UserError):
            contract.action_confirm_contract()  # No se puede confirmar desde en progreso
    
    def test_contract_number_unique_validation(self):
        """Test validación de unicidad de número de contrato"""
        # Crear primer contrato con número específico
        contract1 = self.env['contract.contract'].create({
            'name': 'Primer Contrato',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'numero_contrato': 'CONT-2025-001',
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Intentar crear segundo contrato con mismo número
        with self.assertRaises(ValidationError):
            self.env['contract.contract'].create({
                'name': 'Segundo Contrato',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'numero_contrato': 'CONT-2025-001',
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
    
    def test_onchange_validations(self):
        """Test validaciones en onchange"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Onchange',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Test onchange de fecha inicio
        contract._onchange_fecha_inicio()
        expected_fin = date.today() + timedelta(days=30)  # 30 días por defecto
        self.assertEqual(contract.fecha_fin, expected_fin)
        
        # Test onchange de partner con términos de pago
        partner_with_payment_term = self.env['res.partner'].create({
            'name': 'Cliente con Términos',
            'property_payment_term_id': self.env['account.payment.term'].create({
                'name': 'Pago a 30 días'
            }).id,
        })
        
        contract.partner_id = partner_with_payment_term.id
        contract._onchange_partner_id()
        
        self.assertEqual(contract.payment_term_id.id, partner_with_payment_term.property_payment_term_id.id)


class TestContractServicioValidation(TransactionCase):
    """Tests para validaciones del modelo ContractServicio"""
    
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
            'name': 'Contrato para Validaciones',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
    
    def test_required_fields_servicio(self):
        """Test campos requeridos en servicio"""
        # Test sin nombre
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'cantidad': 1,
                'precio': 100.0,
            })
        
        # Test sin cantidad
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio sin cantidad',
                'precio': 100.0,
            })
        
        # Test sin precio
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio sin precio',
                'cantidad': 1,
            })
        
        # Test sin contrato
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'name': 'Servicio sin contrato',
                'cantidad': 1,
                'precio': 100.0,
            })
    
    def test_quantity_validation(self):
        """Test validación de cantidad"""
        # Test cantidad cero
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio cantidad cero',
                'cantidad': 0,
                'precio': 100.0,
            })
        
        # Test cantidad negativa
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio cantidad negativa',
                'cantidad': -1,
                'precio': 100.0,
            })
    
    def test_price_validation(self):
        """Test validación de precio"""
        # Test precio negativo
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio precio negativo',
                'cantidad': 1,
                'precio': -100.0,
            })
        
        # Test precio cero (debería estar permitido)
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio precio cero',
            'cantidad': 1,
            'precio': 0.0,
        })
        self.assertTrue(servicio.id)
    
    def test_horas_estimadas_validation(self):
        """Test validación de horas estimadas"""
        # Test horas negativas
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio horas negativas',
                'cantidad': 1,
                'precio': 100.0,
                'horas_estimadas': -10,
            })
        
        # Test horas normales (debería estar permitido)
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio con horas',
            'cantidad': 1,
            'precio': 100.0,
            'horas_estimadas': 40,
        })
        self.assertTrue(servicio.id)
    
    def test_dias_duracion_validation(self):
        """Test validación de días de duración"""
        # Test días negativos
        with self.assertRaises(ValidationError):
            self.env['contract.servicio'].create({
                'contract_id': self.contract.id,
                'name': 'Servicio días negativos',
                'cantidad': 1,
                'precio': 100.0,
                'dias_duracion': -5,
            })
        
        # Test días normales (debería estar permitido)
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio con días',
            'cantidad': 1,
            'precio': 100.0,
            'dias_duracion': 15,
        })
        self.assertTrue(servicio.id)
    
    def test_onchange_validations_servicio(self):
        """Test validaciones en onchange de servicio"""
        # Test onchange de cantidad y precio
        servicio = self.env['contract.servicio'].create({
            'contract_id': self.contract.id,
            'name': 'Servicio para onchange',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        # Intentar cambiar cantidad a cero
        with self.assertRaises(ValidationError):
            servicio.cantidad = 0
            servicio._onchange_cantidad_precio()
        
        # Intentar cambiar precio a negativo
        with self.assertRaises(ValidationError):
            servicio.precio = -50
            servicio._onchange_cantidad_precio()


class TestContractAnexoValidation(TransactionCase):
    """Tests para validaciones del modelo ContractAnexo"""
    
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
    
    def test_required_fields_anexo(self):
        """Test campos requeridos en anexo"""
        # Test sin nombre
        with self.assertRaises(ValidationError):
            self.env['contract.anexo'].create({
                'contract_id': self.contract.id,
                'tipo_anexo': 'especificaciones',
            })
        
        # Test sin tipo de anexo
        with self.assertRaises(ValidationError):
            self.env['contract.anexo'].create({
                'contract_id': self.contract.id,
                'name': 'Anexo sin tipo',
            })
        
        # Test sin contrato
        with self.assertRaises(ValidationError):
            self.env['contract.anexo'].create({
                'name': 'Anexo sin contrato',
                'tipo_anexo': 'especificaciones',
            })
    
    def test_unique_name_per_contract_validation(self):
        """Test validación de unicidad de nombre por contrato"""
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
        
        # Debería funcionar en contrato diferente
        contract2 = self.env['contract.contract'].create({
            'name': 'Segundo Contrato',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        anexo = self.env['contract.anexo'].create({
            'contract_id': contract2.id,
            'name': 'Anexo Duplicado',  # Mismo nombre pero contrato diferente
            'tipo_anexo': 'especificaciones',
        })
        self.assertTrue(anexo.id)
    
    def test_dates_validation_anexo(self):
        """Test validación de fechas en anexo"""
        # Test fecha de aprobación anterior a fecha de entrega
        with self.assertRaises(ValidationError):
            self.env['contract.anexo'].create({
                'contract_id': self.contract.id,
                'name': 'Anexo fechas inválidas',
                'tipo_anexo': 'especificaciones',
                'fecha_entrega': date.today(),
                'fecha_aprobacion': date.today() - timedelta(days=1),
            })
        
        # Test fechas válidas
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo fechas válidas',
            'tipo_anexo': 'especificaciones',
            'fecha_entrega': date.today() + timedelta(days=7),
            'fecha_aprobacion': date.today() + timedelta(days=10),
        })
        self.assertTrue(anexo.id)
    
    def test_state_transition_validation_anexo(self):
        """Test validación de transiciones de estado en anexo"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo para estados',
            'tipo_anexo': 'especificaciones',
        })
        
        # Test transiciones válidas
        anexo.action_send_for_review()
        self.assertEqual(anexo.state, 'review')
        
        anexo.action_approve()
        self.assertEqual(anexo.state, 'approved')
        
        # Test transición inválida desde aprobado
        with self.assertRaises(ValidationError):
            anexo.action_cancel()
    
    def test_approval_workflow_validation(self):
        """Test validaciones del flujo de aprobación"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo para aprobación',
            'tipo_anexo': 'especificaciones',
            'state': 'draft',
        })
        
        # No se puede aprobar si no está en review
        anexo.action_approve()
        self.assertEqual(anexo.state, 'approved')
        
        # Volver a aprobar debería funcionar
        anexo.action_approve()
        self.assertTrue(anexo.approved)
        
        # Crear otro anexo para test de rechazo
        anexo2 = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo para rechazo',
            'tipo_anexo': 'cronograma',
            'state': 'draft',
        })
        
        anexo2.action_send_for_review()
        anexo2.action_reject()
        
        self.assertEqual(anexo2.state, 'rejected')
        self.assertFalse(anexo2.approved)
    
    def test_required_fields_by_type_validation(self):
        """Test validación de campos requeridos por tipo"""
        anexo = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo campos requeridos',
            'tipo_anexo': 'especificaciones',
        })
        
        required_fields = anexo.get_required_fields()
        
        # Verificar que se devuelven campos para cada tipo
        self.assertIsInstance(required_fields, list)
        self.assertIn('name', required_fields)
    
    def test_validity_for_contract_validation(self):
        """Test validación de validez para contrato"""
        # Anexo no requerido
        anexo_optional = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo opcional',
            'tipo_anexo': 'especificaciones',
            'required': False,
        })
        
        self.assertTrue(anexo_optional.is_valid_for_contract())
        
        # Anexo requerido y aprobado
        anexo_required_approved = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo requerido aprobado',
            'tipo_anexo': 'especificaciones',
            'required': True,
            'approved': True,
        })
        
        self.assertTrue(anexo_required_approved.is_valid_for_contract())
        
        # Anexo requerido pero no aprobado
        anexo_required_not_approved = self.env['contract.anexo'].create({
            'contract_id': self.contract.id,
            'name': 'Anexo requerido no aprobado',
            'tipo_anexo': 'especificaciones',
            'required': True,
            'approved': False,
        })
        
        self.assertFalse(anexo_required_not_approved.is_valid_for_contract())


class TestBusinessLogicValidation(TransactionCase):
    """Tests para validaciones de lógica de negocio"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
        })
        
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
        })
    
    def test_contract_completion_validation(self):
        """Test validación de completitud del contrato"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Completitud',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicio
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio requerido',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        # Completar workflow hasta en progreso
        contract.action_send_contract()
        contract.action_confirm_contract()
        contract.action_start_services()
        
        # Intentar completar sin estar todo pagado (debería fallar)
        with self.assertRaises(UserError):
            contract.action_complete_contract()
    
    def test_contract_renewal_validation(self):
        """Test validación de renovación"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Renovación',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today() - timedelta(days=60),
            'fecha_fin': date.today() - timedelta(days=30),
        })
        
        # Agregar servicio
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio para renovación',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        # Completar contrato
        contract.action_send_contract()
        contract.action_confirm_contract()
        contract.action_start_services()
        
        # Simular que se marcó como completado
        contract.state = 'completed'
        
        # Renovar contrato
        renewal = contract.action_renew_contract()
        
        self.assertIsNotNone(renewal)
        if 'res_id' in renewal:
            new_contract = self.env['contract.contract'].browse(renewal['res_id'])
            self.assertEqual(new_contract.state, 'draft')
            self.assertIn('(Copia)', new_contract.name)
    
    def test_contract_cancellation_validation(self):
        """Test validación de cancelación"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Cancelación',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicio
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio para cancelación',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        # Cancelar desde diferentes estados
        contract.action_send_contract()
        contract.action_cancel_contract()
        self.assertEqual(contract.state, 'cancelled')
        
        # Intentar cancelar nuevamente
        with self.assertRaises(UserError):
            contract.action_cancel_contract()
        
        # Crear nuevo contrato para probar cancelación desde completado
        contract2 = self.env['contract.contract'].create({
            'name': 'Contrato Completado',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today() - timedelta(days=60),
            'fecha_fin': date.today() - timedelta(days=30),
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract2.id,
            'name': 'Servicio completado',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        contract2.state = 'completed'
        
        # No se puede cancelar un contrato completado
        with self.assertRaises(UserError):
            contract2.action_cancel_contract()
    
    def test_contract_data_export_validation(self):
        """Test validación de exportación de datos"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Exportación',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios y anexos
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio para exportación',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        self.env['contract.anexo'].create({
            'contract_id': contract.id,
            'name': 'Anexo para exportación',
            'tipo_anexo': 'especificaciones',
        })
        
        # Exportar datos
        export_data = contract.export_contract_data()
        
        self.assertIsInstance(export_data, dict)
        self.assertIn('type', export_data)
        self.assertEqual(export_data['type'], 'ir.actions.report')
    
    def test_contract_bank_accounts_validation(self):
        """Test validación de cuentas bancarias"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Bancario',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Sin cuentas bancarias debería manejar gracefully
        contract._compute_bank_accounts()
        self.assertIsNotNone(contract.bank_account_ids)
        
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
        
        self.assertIn(bank_account, contract.bank_account_ids)
        self.assertIn('Banco de Prueba', contract.bank_account_details)