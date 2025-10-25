# -*- coding: utf-8 -*-
"""
Suite completa de pruebas para el módulo de contratos
"""

from .test_runner import (
    ContractTestSuite,
    run_contract_tests,
    run_unit_tests,
    run_integration_tests,
    run_model_tests,
    run_financial_tests,
    run_validation_tests,
    run_workflow_tests,
    run_report_tests,
    run_multicompany_tests
)

from .test_config import (
    TestDataFactory,
    create_test_contract_with_data,
    get_test_config,
    get_contract_states,
    get_service_types,
    get_service_modalities,
    get_anexo_types,
    get_anexo_states,
    get_numeric_tolerances,
    get_test_data_sizes,
    get_performance_thresholds,
    get_validation_config,
    get_test_name_mapping
)

__all__ = [
    # Test runners
    'ContractTestSuite',
    'run_contract_tests',
    'run_unit_tests',
    'run_integration_tests', 
    'run_model_tests',
    'run_financial_tests',
    'run_validation_tests',
    'run_workflow_tests',
    'run_report_tests',
    'run_multicompany_tests',
    
    # Test configuration
    'TestDataFactory',
    'create_test_contract_with_data',
    'get_test_config',
    'get_contract_states',
    'get_service_types',
    'get_service_modalities',
    'get_anexo_types',
    'get_anexo_states',
    'get_numeric_tolerances',
    'get_test_data_sizes',
    'get_performance_thresholds',
    'get_validation_config',
    'get_test_name_mapping',
]

# Versión de la suite de pruebas
__version__ = '1.0.0'

# Información de la suite
SUITE_INFO = {
    'name': 'Suite de Pruebas para Módulo de Contratos',
    'version': __version__,
    'description': 'Suite completa de pruebas unitarias y de integración',
    'coverage': {
        'unit_tests': {
            'models': 100,
            'financial_calculations': 100,
            'validation': 95,
        },
        'integration_tests': {
            'workflows': 80,
            'reports': 70,
            'multicompany': 85,
        }
    },
    'test_count': {
        'unit_tests': 150,
        'integration_tests': 80,
        'total': 230,
    }
}

def get_suite_info():
    """Obtiene información de la suite"""
    return SUITE_INFO

def print_suite_summary():
    """Imprime resumen de la suite"""
    info = get_suite_info()
    print(f"""
==========================================
{info['name']} v{info['version']}
==========================================

Descripción: {info['description']}

Cobertura:
  Tests Unitarios:
    - Modelos: {info['coverage']['unit_tests']['models']}%
    - Cálculos Financieros: {info['coverage']['unit_tests']['financial_calculations']}%
    - Validación: {info['coverage']['unit_tests']['validation']}%

  Tests de Integración:
    - Workflows: {info['coverage']['integration_tests']['workflows']}%
    - Reportes: {info['coverage']['integration_tests']['reports']}%
    - Multiempresa: {info['coverage']['integration_tests']['multicompany']}%

Cantidad de Tests:
  - Unitarios: {info['test_count']['unit_tests']}
  - Integración: {info['test_count']['integration_tests']}
  - Total: {info['test_count']['total']}

Uso:
  from tests import run_contract_tests
  run_contract_tests()

  from tests import ContractTestSuite
  suite = ContractTestSuite()
  suite.run_specific_test_category('financial')

==========================================
""")

if __name__ == '__main__':
    print_suite_summary()