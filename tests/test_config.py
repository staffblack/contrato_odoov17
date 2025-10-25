# -*- coding: utf-8 -*-
"""
Configuración adicional para la suite de pruebas
"""

import unittest
from datetime import date, timedelta

# Configuración global para tests
TEST_CONFIG = {
    'default_company': {
        'name': 'Empresa de Prueba',
        'currency_id': 'base.USD',
    },
    'default_partner': {
        'name': 'Cliente de Prueba',
        'company_type': 'person',
    },
    'default_product': {
        'name': 'Servicio de Prueba',
        'type': 'service',
        'list_price': 100.0,
    },
    'default_tax': {
        'name': 'IVA 12%',
        'amount': 12.0,
        'amount_type': 'percent',
        'type_tax_use': 'sale',
    },
    'test_dates': {
        'today': date.today(),
        'tomorrow': date.today() + timedelta(days=1),
        'yesterday': date.today() - timedelta(days=1),
        'next_week': date.today() + timedelta(days=7),
        'next_month': date.today() + timedelta(days=30),
        'last_month': date.today() - timedelta(days=30),
    },
}

# Estados de contrato para tests
CONTRACT_STATES = [
    ('draft', 'Borrador'),
    ('sent', 'Enviado'),
    ('confirmed', 'Confirmado'),
    ('in_progress', 'En Progreso'),
    ('completed', 'Completado'),
    ('cancelled', 'Cancelado'),
    ('expired', 'Expirado'),
]

# Tipos de servicio para tests
SERVICE_TYPES = [
    ('asesoria', 'Asesoría'),
    ('capacitacion', 'Capacitación'),
    ('consultoria', 'Consultoría'),
    ('desarrollo', 'Desarrollo'),
    ('revision', 'Revisión'),
    ('correccion', 'Corrección'),
    ('publicacion', 'Publicación'),
    ('otro', 'Otro'),
]

# Modalidades para tests
SERVICE_MODALITIES = [
    ('presencial', 'Presencial'),
    ('virtual', 'Virtual'),
    ('hibrida', 'Híbrida'),
    ('documento', 'Solo Documento'),
]

# Tipos de anexo para tests
ANEXO_TYPES = [
    ('especificaciones', 'Especificaciones Técnicas'),
    ('cronograma', 'Cronograma'),
    ('presupuesto', 'Presupuesto Detallado'),
    ('metodologia', 'Metodología'),
    ('cv_especialista', 'CV del Especialista'),
    ('certificaciones', 'Certificaciones'),
    ('referencias', 'Referencias'),
    ('formatos', 'Formatos y Plantillas'),
    ('otro', 'Otro'),
]

# Estados de anexo para tests
ANEXO_STATES = [
    ('draft', 'Borrador'),
    ('review', 'En Revisión'),
    ('approved', 'Aprobado'),
    ('rejected', 'Rechazado'),
    ('cancelled', 'Cancelado'),
]

# Configuración de tolerancias para tests numéricos
NUMERIC_TOLERANCES = {
    'amount_precision': 2,      # Precisión para montos
    'quantity_precision': 2,    # Precisión para cantidades
    'percentage_precision': 2,  # Precisión para porcentajes
}

# Configuración de test de datos
TEST_DATA_SIZES = {
    'small_contract': {
        'services_count': 1,
        'anexos_count': 0,
        'total_amount_range': (100, 1000),
    },
    'medium_contract': {
        'services_count': 3,
        'anexos_count': 2,
        'total_amount_range': (1000, 10000),
    },
    'large_contract': {
        'services_count': 10,
        'anexos_count': 5,
        'total_amount_range': (10000, 100000),
    },
}

# Configuración de test de performance
PERFORMANCE_THRESHOLDS = {
    'contract_creation_time': 1.0,      # segundos
    'calculation_time': 0.1,            # segundos
    'report_generation_time': 2.0,      # segundos
    'workflow_transition_time': 0.5,    # segundos
}

# Configuración de validaciones de test
VALIDATION_CONFIG = {
    'enforce_required_fields': True,
    'enforce_date_constraints': True,
    'enforce_amount_positive': True,
    'enforce_state_transitions': True,
    'enforce_unique_constraints': True,
    'enforce_multicompany_isolation': True,
}

# Mapeo de nombres de test para reportes
TEST_NAME_MAPPING = {
    'TestContractModel': 'Modelos de Contratos',
    'TestContractServicioModel': 'Modelos de Servicios',
    'TestContractAnexoModel': 'Modelos de Anexos',
    'TestContractFinancialCalculations': 'Cálculos Financieros',
    'TestContractFinancialConstraints': 'Restricciones Financieras',
    'TestServiceFinancialOperations': 'Operaciones Financieras de Servicios',
    'TestContractValidation': 'Validaciones de Contratos',
    'TestContractServicioValidation': 'Validaciones de Servicios',
    'TestContractAnexoValidation': 'Validaciones de Anexos',
    'TestBusinessLogicValidation': 'Validaciones de Lógica de Negocio',
    'TestContractWorkflows': 'Flujos de Trabajo',
    'TestContractReports': 'Generación de Reportes',
    'TestContractWordTemplate': 'Plantillas Word',
    'TestMulticompanyValidation': 'Validación Multiempresa',
    'TestMulticompanySecurity': 'Seguridad Multiempresa',
}

def get_test_config():
    """Obtiene configuración de tests"""
    return TEST_CONFIG

def get_contract_states():
    """Obtiene estados de contrato para tests"""
    return CONTRACT_STATES

def get_service_types():
    """Obtiene tipos de servicio para tests"""
    return SERVICE_TYPES

def get_service_modalities():
    """Obtiene modalidades para tests"""
    return SERVICE_MODALITIES

def get_anexo_types():
    """Obtiene tipos de anexo para tests"""
    return ANEXO_TYPES

def get_anexo_states():
    """Obtiene estados de anexo para tests"""
    return ANEXO_STATES

def get_numeric_tolerances():
    """Obtiene tolerancias numéricas"""
    return NUMERIC_TOLERANCES

def get_test_data_sizes():
    """Obtiene tamaños de datos para tests"""
    return TEST_DATA_SIZES

def get_performance_thresholds():
    """Obtiene umbrales de performance"""
    return PERFORMANCE_THRESHOLDS

def get_validation_config():
    """Obtiene configuración de validaciones"""
    return VALIDATION_CONFIG

def get_test_name_mapping():
    """Obtiene mapeo de nombres de test"""
    return TEST_NAME_MAPPING


class TestDataFactory:
    """Factory para crear datos de prueba consistentes"""
    
    @staticmethod
    def create_company_data(name=None, company_id=None):
        """Crea datos de empresa para tests"""
        return {
            'name': name or 'Empresa Test',
            'currency_id': company_id.currency_id.id if company_id else None,
            'representative_name': 'Representante Test',
            'representative_id': '1234567890',
            'vat': '1234567890',
        }
    
    @staticmethod
    def create_partner_data(name=None, company_id=None, is_company=False):
        """Crea datos de partner para tests"""
        return {
            'name': name or 'Cliente Test',
            'company_type': 'company' if is_company else 'person',
            'company_id': company_id.id if company_id else None,
        }
    
    @staticmethod
    def create_contract_data(name=None, partner_id=None, company_id=None, 
                           start_date=None, end_date=None, state='draft'):
        """Crea datos de contrato para tests"""
        return {
            'name': name or 'Contrato Test',
            'partner_id': partner_id.id if partner_id else None,
            'company_id': company_id.id if company_id else None,
            'fecha_firma': date.today(),
            'fecha_inicio': start_date or date.today(),
            'fecha_fin': end_date or (date.today() + timedelta(days=30)),
            'state': state,
        }
    
    @staticmethod
    def create_service_data(name=None, contract_id=None, quantity=1, 
                          price=100.0, service_type='asesoria', modality='virtual'):
        """Crea datos de servicio para tests"""
        return {
            'name': name or 'Servicio Test',
            'contract_id': contract_id.id if contract_id else None,
            'cantidad': quantity,
            'precio': price,
            'tipo_servicio': service_type,
            'modalidad': modality,
            'descripcion': f'Descripción de {name or "servicio"}',
        }
    
    @staticmethod
    def create_anexo_data(name=None, contract_id=None, anexo_type='especificaciones'):
        """Crea datos de anexo para tests"""
        return {
            'name': name or 'Anexo Test',
            'contract_id': contract_id.id if contract_id else None,
            'tipo_anexo': anexo_type,
            'descripcion': f'Descripción de {name or "anexo"}',
        }


def create_test_contract_with_data(size='medium'):
    """Crea un contrato completo con datos de prueba"""
    factory = TestDataFactory
    
    # Crear empresa y cliente
    company = factory.create_company_data()
    partner = factory.create_partner_data()
    
    # Crear contrato
    contract_data = factory.create_contract_data()
    
    # Configurar servicios según tamaño
    service_configs = TEST_DATA_SIZES[size]
    services = []
    for i in range(service_configs['services_count']):
        service_data = factory.create_service_data(
            name=f'Servicio {i+1}',
            quantity=i+1,
            price=(i+1)*100.0
        )
        services.append(service_data)
    
    # Configurar anexos
    anexos = []
    for i in range(service_configs['anexos_count']):
        anexo_data = factory.create_anexo_data(
            name=f'Anexo {i+1}',
            anexo_type=ANEXO_TYPES[i % len(ANEXO_TYPES)][0]
        )
        anexos.append(anexo_data)
    
    return {
        'company': company,
        'partner': partner,
        'contract': contract_data,
        'services': services,
        'anexos': anexos,
    }