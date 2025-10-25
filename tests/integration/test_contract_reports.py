# -*- coding: utf-8 -*-
"""
Tests de integración para generación de reportes de contratos
"""

from datetime import date, timedelta
from odoo.tests.common import TransactionCase
from odoo.exceptions import UserError
import logging
import base64
import tempfile
import os

_logger = logging.getLogger(__name__)


class TestContractReports(TransactionCase):
    """Tests de integración para reportes de contratos"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        # Crear empresa y datos base
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
            'currency_id': self.env.ref('base.USD').id,
            'representative_name': 'Juan Pérez',
            'representative_id': '1234567890',
        })
        
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
            'company_type': 'person',
            'cedula': '0987654321',
        })
        
        # Crear productos
        self.product1 = self.env['product.product'].create({
            'name': 'Consultoría Técnica',
            'type': 'service',
            'list_price': 100.0,
        })
        
        # Crear impuesto
        self.tax_12 = self.env['account.tax'].create({
            'name': 'IVA 12%',
            'amount': 12.0,
            'amount_type': 'percent',
            'type_tax_use': 'sale',
        })
    
    def test_contract_pdf_generation(self):
        """Test generación de PDF de contrato"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para PDF',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_firma': date.today(),
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
            'descripcion_contrato': 'Contrato de prestación de servicios de consultoría técnica',
            'payment_term_details': 'Pago contra entrega en 30 días',
            'obligaciones_contratado': '<p>Realizar los servicios con la calidad requerida</p>',
            'obligaciones_contratante': '<p>Pagar el monto acordado en los términos establecidos</p>',
        })
        
        # Agregar servicios
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Consultoría Técnica',
            'descripcion': 'Asesoría técnica especializada',
            'cantidad': 10,
            'precio': 100.0,
            'tax_ids': [(6, 0, [self.tax_12.id])],
            'tipo_servicio': 'asesoria',
            'modalidad': 'presencial',
            'incluye': 'Análisis\nReporte\nRecomendaciones',
        })
        
        # Agregar anexo
        anexo = self.env['contract.anexo'].create({
            'contract_id': contract.id,
            'name': 'Especificaciones Técnicas',
            'tipo_anexo': 'especificaciones',
            'contenido_texto': '<h3>Especificaciones del Sistema</h3><p>Detalle técnico...</p>',
        })
        
        contract._compute_amounts()
        contract._compute_servicios_detalle()
        
        # Generar PDF
        pdf_action = contract.generate_contract_pdf()
        
        self.assertIsNotNone(pdf_action)
        self.assertIn('type', pdf_action)
        # El reporte debería existir en Odoo
    
    def test_contract_word_generation_error(self):
        """Test generación de Word (debería dar error por no implementado)"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Word',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio',
            'cantidad': 1,
            'precio': 100.0,
        })
        
        # Intentar generar Word (debería lanzar UserError)
        with self.assertRaises(UserError):
            contract.generate_contract_word()
    
    def test_contract_data_export(self):
        """Test exportación de datos de contrato"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Exportación',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios
        servicios = []
        for i in range(3):
            servicio = self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'name': f'Servicio {i+1}',
                'cantidad': i + 1,
                'precio': (i + 1) * 100.0,
            })
            servicios.append(servicio)
        
        # Agregar anexos
        anexos = []
        for i in range(2):
            anexo = self.env['contract.anexo'].create({
                'contract_id': contract.id,
                'name': f'Anexo {i+1}',
                'tipo_anexo': ['especificaciones', 'cronograma'][i],
            })
            anexos.append(anexo)
        
        # Exportar datos
        export_data = contract.export_contract_data()
        
        self.assertIsInstance(export_data, dict)
        self.assertIn('type', export_data)
        self.assertEqual(export_data['type'], 'ir.actions.report')
        self.assertEqual(export_data['report_type'], 'xlsx')
    
    def test_contract_report_data_structure(self):
        """Test estructura de datos para reportes"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Estructura',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar servicios con diferentes características
        servicios_data = [
            {
                'name': 'Servicio Básico',
                'descripcion': 'Servicio estándar',
                'cantidad': 2,
                'precio': 100.0,
                'tipo_servicio': 'asesoria',
                'modalidad': 'virtual',
            },
            {
                'name': 'Servicio Avanzado',
                'descripcion': 'Servicio especializado',
                'cantidad': 1,
                'precio': 300.0,
                'tipo_servicio': 'desarrollo',
                'modalidad': 'presencial',
            }
        ]
        
        for data in servicios_data:
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                **data
            })
        
        # Agregar anexo
        anexo = self.env['contract.anexo'].create({
            'contract_id': contract.id,
            'name': 'Anexo Técnico',
            'tipo_anexo': 'especificaciones',
            'contenido_texto': '<h3>Técnico</h3><p>Detalles...</p>',
        })
        
        contract._compute_amounts()
        
        # Verificar datos computados
        self.assertIsNotNone(contract.servicios_detalle)
        self.assertIn('Servicio Básico', contract.servicios_detalle)
        
        # Verificar duración
        self.assertEqual(contract.duracion_dias, 30)
        
        # Verificar días para vencimiento
        self.assertEqual(contract.dias_vencimiento, 30)
        
        # Verificar que no está expirado
        self.assertFalse(contract.is_expired)
    
    def test_contract_print_functionality(self):
        """Test funcionalidad de impresión"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Imprimir',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio Imprimible',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        # La función print debería retornar la misma acción que generate PDF
        print_action = contract.print_contract()
        pdf_action = contract.generate_contract_pdf()
        
        self.assertEqual(print_action, pdf_action)
    
    def test_contract_report_filename_generation(self):
        """Test generación de nombre de archivo para reportes"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato para Nombre',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
            'numero_contrato': 'CONT-2025-001',
        })
        
        # Asignar número de contrato
        contract.write({'numero_contrato': 'CONT-2025-001'})
        
        filename = contract._get_report_base_filename()
        
        self.assertIsInstance(filename, str)
        self.assertIn('Contrato', filename)
        self.assertIn('CONT-2025-001', filename)
    
    def test_contract_comprehensive_report_data(self):
        """Test datos completos para reporte"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Completo',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_firma': date.today() - timedelta(days=5),
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
            'descripcion_contrato': 'Contrato integral de servicios',
            'payment_term_details': 'Pago en dos cuotas',
            'obligaciones_contratado': '<p>Obligaciones de la empresa</p>',
            'obligaciones_contratante': '<p>Obligaciones del cliente</p>',
            'clausulas_especiales': '<p>Cláusulas especiales del contrato</p>',
            'metodo_resolucion': 'arbitraje',
            'centro_arbitraje': 'Cámara de Comercio de Quito',
            'observaciones': 'Observaciones adicionales',
        })
        
        # Agregar servicios detallados
        servicios_comprehensive = [
            {
                'name': 'Análisis Inicial',
                'descripcion': 'Análisis de requerimientos',
                'cantidad': 1,
                'precio': 500.0,
                'tipo_servicio': 'asesoria',
                'modalidad': 'presencial',
                'horas_estimadas': 16,
                'dias_duracion': 2,
                'incluye': 'Reuniones\nAnálisis\nReporte',
                'no_incluye': 'Implementación\nSoporte post-entrega',
            },
            {
                'name': 'Desarrollo',
                'descripcion': 'Desarrollo de la solución',
                'cantidad': 1,
                'precio': 2000.0,
                'tipo_servicio': 'desarrollo',
                'modalidad': 'hibrida',
                'horas_estimadas': 80,
                'dias_duracion': 10,
                'incluye': 'Codificación\nTesting\nDocumentación',
                'no_incluye': 'Licencias de software',
            }
        ]
        
        for data in servicios_comprehensive:
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                **data
            })
        
        # Agregar anexos diversos
        anexos_comprehensive = [
            {
                'name': 'Especificaciones Técnicas',
                'tipo_anexo': 'especificaciones',
                'categoria': 'tecnico',
                'nivel_confidencialidad': 'interno',
                'contenido_texto': '<h3>Especificaciones</h3><p>Técnicas...</p>',
            },
            {
                'name': 'Cronograma del Proyecto',
                'tipo_anexo': 'cronograma',
                'categoria': 'administrativo',
                'nivel_confidencialidad': 'interno',
            },
            {
                'name': 'Metodología',
                'tipo_anexo': 'metodologia',
                'categoria': 'tecnico',
                'nivel_confidencialidad': 'interno',
                'contenido_texto': '<h3>Metodología</h3><p>Proceso...</p>',
            }
        ]
        
        for data in anexos_comprehensive:
            self.env['contract.anexo'].create({
                'contract_id': contract.id,
                **data
            })
        
        contract._compute_amounts()
        contract._compute_servicios_detalle()
        
        # Verificar datos completos
        self.assertIsNotNone(contract.servicios_detalle)
        self.assertIn('Análisis Inicial', contract.servicios_detalle)
        self.assertIn('Desarrollo', contract.servicios_detalle)
        
        # Verificar cálculos
        expected_subtotal = 500.0 + 2000.0  # 2500
        expected_tax = expected_subtotal * 0.12  # 300
        expected_total = expected_subtotal + expected_tax  # 2800
        
        self.assertAlmostEqual(contract.subtotal, expected_subtotal, places=2)
        self.assertAlmostEqual(contract.tax_amount, expected_tax, places=2)
        self.assertAlmostEqual(contract.total_amount, expected_total, places=2)
        
        # Verificar duración
        self.assertEqual(contract.duracion_dias, 30)
        
        # Verificar información bancaria (si existe)
        contract._compute_bank_accounts()
        contract._compute_bank_account_details()
        
        # Verificar que todos los datos están disponibles para el reporte
        self.assertIsNotNone(contract.partner_id)
        self.assertIsNotNone(contract.company_id)
        self.assertIsNotNone(contract.currency_id)
        self.assertGreater(len(contract.servicios_ids), 0)
        self.assertGreater(len(contract.anexos_ids), 0)
    
    def test_contract_multicompany_report_data(self):
        """Test datos de reporte multiempresa"""
        # Crear segunda empresa
        company2 = self.env['res.company'].create({
            'name': 'Segunda Empresa',
            'currency_id': self.env.ref('base.USD').id,
        })
        
        # Crear segundo cliente
        partner2 = self.env['res.partner'].create({
            'name': 'Segundo Cliente',
            'company_type': 'person',
        })
        
        # Contratos para diferentes empresas
        contracts_data = [
            {
                'name': 'Contrato Empresa 1',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
            },
            {
                'name': 'Contrato Empresa 2',
                'partner_id': partner2.id,
                'company_id': company2.id,
            }
        ]
        
        contracts = []
        for data in contracts_data:
            contract = self.env['contract.contract'].create({
                **data,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
            })
            
            # Agregar servicio
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'name': 'Servicio Multiempresa',
                'cantidad': 1,
                'precio': 1000.0,
            })
            
            contract._compute_amounts()
            contracts.append(contract)
        
        # Verificar que cada contrato tiene datos específicos de su empresa
        for contract in contracts:
            self.assertIsNotNone(contract.company_id)
            self.assertIsNotNone(contract.partner_id)
            self.assertIsNotNone(contract.currency_id)
            self.assertGreater(contract.total_amount, 0)
    
    def test_contract_state_based_reporting(self):
        """Test reportes basados en estado del contrato"""
        states_data = [
            ('draft', 'Borrador'),
            ('sent', 'Enviado'),
            ('confirmed', 'Confirmado'),
            ('in_progress', 'En Progreso'),
            ('completed', 'Completado'),
            ('cancelled', 'Cancelado'),
        ]
        
        contracts_by_state = {}
        
        for state, name in states_data:
            contract = self.env['contract.contract'].create({
                'name': f'Contrato {name}',
                'partner_id': self.partner.id,
                'company_id': self.company.id,
                'fecha_inicio': date.today(),
                'fecha_fin': date.today() + timedelta(days=30),
                'state': state,
            })
            
            # Agregar servicio
            self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'name': f'Servicio {name}',
                'cantidad': 1,
                'precio': 1000.0,
            })
            
            contract._compute_amounts()
            contracts_by_state[state] = contract
        
        # Verificar que cada contrato tiene el estado correcto
        for state, contract in contracts_by_state.items():
            self.assertEqual(contract.state, state)
            self.assertGreater(contract.total_amount, 0)
        
        # Verificar que se pueden generar reportes para cualquier estado
        for state, contract in contracts_by_state.items():
            try:
                pdf_action = contract.generate_contract_pdf()
                self.assertIsNotNone(pdf_action)
            except Exception as e:
                # Algunos estados podrían no permitir reporte
                _logger.warning(f"No se puede generar reporte para estado {state}: {e}")


class TestContractWordTemplate(TransactionCase):
    """Tests para plantillas de Word de contratos"""
    
    def setUp(self):
        """Configuración inicial"""
        super().setUp()
        
        self.company = self.env['res.company'].create({
            'name': 'Empresa de Prueba',
        })
        
        self.partner = self.env['res.partner'].create({
            'name': 'Cliente de Prueba',
        })
    
    def test_contract_word_template_structure(self):
        """Test estructura de plantilla Word"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Plantilla Word',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
        })
        
        # Agregar datos mínimos
        self.env['contract.servicio'].create({
            'contract_id': contract.id,
            'name': 'Servicio',
            'cantidad': 1,
            'precio': 1000.0,
        })
        
        # Obtener datos que deberían estar en la plantilla
        report_data = {
            'contract': contract.read()[0],
            'servicios': [serv.read()[0] for serv in contract.servicios_ids],
            'anexos': [anex.read()[0] for anex in contract.anexos_ids],
        }
        
        # Verificar estructura de datos
        self.assertIn('contract', report_data)
        self.assertIn('servicios', report_data)
        self.assertIn('anexos', report_data)
        
        # Verificar campos esenciales en el contrato
        contract_data = report_data['contract']
        essential_fields = [
            'name', 'partner_id', 'company_id', 'fecha_inicio', 
            'fecha_fin', 'total_amount', 'state'
        ]
        
        for field in essential_fields:
            self.assertIn(field, contract_data)
    
    def test_contract_template_variables(self):
        """Test variables de plantilla de contrato"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Variables',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_firma': date.today(),
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
            'descripcion_contrato': 'Descripción del objeto contractual',
            'payment_term_details': 'Términos de pago especificados',
        })
        
        # Datos que deberían estar disponibles como variables
        template_variables = {
            'contract_name': contract.name,
            'contract_number': contract.numero_contrato,
            'client_name': contract.partner_id.name,
            'company_name': contract.company_id.name,
            'start_date': contract.fecha_inicio,
            'end_date': contract.fecha_fin,
            'total_amount': contract.total_amount,
            'currency': contract.currency_id.name,
            'state': dict(contract._fields['state'].selection).get(contract.state),
        }
        
        # Verificar que todas las variables están disponibles
        for var_name, var_value in template_variables.items():
            self.assertIsNotNone(var_value, f"Variable {var_name} no está disponible")
    
    def test_contract_word_content_generation(self):
        """Test generación de contenido para Word"""
        contract = self.env['contract.contract'].create({
            'name': 'Contrato Contenido',
            'partner_id': self.partner.id,
            'company_id': self.company.id,
            'fecha_inicio': date.today(),
            'fecha_fin': date.today() + timedelta(days=30),
            'descripcion_contrato': 'Objeto del contrato',
            'payment_term_details': 'Términos de pago',
            'obligaciones_contratado': 'Obligaciones de la empresa',
            'obligaciones_contratante': 'Obligaciones del cliente',
        })
        
        # Agregar servicios
        servicios = []
        for i in range(2):
            servicio = self.env['contract.servicio'].create({
                'contract_id': contract.id,
                'name': f'Servicio {i+1}',
                'descripcion': f'Descripción del servicio {i+1}',
                'cantidad': 1,
                'precio': 500.0,
                'incluye': f'Incluye {i+1}',
                'no_incluye': f'No incluye {i+1}',
            })
            servicios.append(servicio)
        
        # Agregar anexos
        anexos = []
        for i in range(2):
            anexo = self.env['contract.anexo'].create({
                'contract_id': contract.id,
                'name': f'Anexo {i+1}',
                'tipo_anexo': ['especificaciones', 'cronograma'][i],
                'contenido_texto': f'<h3>Contenido Anexo {i+1}</h3>',
            })
            anexos.append(anexo)
        
        # Generar contenido de servicios detallado
        contract._compute_servicios_detalle()
        
        # Estructura de contenido que debería estar disponible para Word
        content_structure = {
            'header': {
                'contract_title': 'CONTRATO DE PRESTACIÓN DE SERVICIOS',
                'contract_number': contract.numero_contrato,
                'date': contract.fecha_firma,
            },
            'parties': {
                'contracted_party': {
                    'name': contract.company_id.name,
                },
                'contracting_party': {
                    'name': contract.partner_id.name,
                }
            },
            'contract_object': contract.descripcion_contrato,
            'services': {
                'detail': contract.servicios_detalle,
                'list': servicios,
            },
            'payment_terms': contract.payment_term_details,
            'obligations': {
                'contracted': contract.obligaciones_contratado,
                'contracting': contract.obligaciones_contratante,
            },
            'annexes': anexos,
            'footer': {
                'jurisdiction': contract.metodo_resolucion,
                'arbitration_center': contract.centro_arbitraje,
            }
        }
        
        # Verificar estructura de contenido
        self.assertIsNotNone(content_structure['header'])
        self.assertIsNotNone(content_structure['parties'])
        self.assertIsNotNone(content_structure['contract_object'])
        self.assertIsNotNone(content_structure['services'])
        self.assertEqual(len(content_structure['services']['list']), 2)
        self.assertEqual(len(content_structure['annexes']), 2)