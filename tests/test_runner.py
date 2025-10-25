# -*- coding: utf-8 -*-
"""
Configuración y ejecución de la suite de pruebas para contratos
"""

import unittest
import logging
from odoo.tests.common import TransactionCase
from odoo.tests.runner import TransactionCaseRunner


class ContractTestSuite:
    """Suite de pruebas para el módulo de contratos"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.test_classes = self._get_test_classes()
    
    def _get_test_classes(self):
        """Obtiene todas las clases de test"""
        return [
            # Tests unitarios - Modelos de datos
            'TestContractModel',
            'TestContractServicioModel', 
            'TestContractAnexoModel',
            
            # Tests unitarios - Cálculos financieros
            'TestContractFinancialCalculations',
            'TestContractFinancialConstraints',
            'TestServiceFinancialOperations',
            
            # Tests unitarios - Validaciones
            'TestContractValidation',
            'TestContractServicioValidation',
            'TestContractAnexoValidation',
            'TestBusinessLogicValidation',
            
            # Tests de integración - Flujos de trabajo
            'TestContractWorkflows',
            
            # Tests de integración - Reportes
            'TestContractReports',
            'TestContractWordTemplate',
            
            # Tests de integración - Multiempresa
            'TestMulticompanyValidation',
            'TestMulticompanySecurity',
        ]
    
    def run_all_tests(self):
        """Ejecuta todos los tests"""
        self.logger.info("Iniciando suite de pruebas para contratos")
        
        # Crear suite de tests
        suite = unittest.TestSuite()
        
        # Agregar tests unitarios
        self._add_unit_tests(suite)
        
        # Agregar tests de integración
        self._add_integration_tests(suite)
        
        # Ejecutar tests
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        # Reportar resultados
        self._report_results(result)
        
        return result
    
    def _add_unit_tests(self, suite):
        """Agrega tests unitarios"""
        self.logger.info("Agregando tests unitarios")
        
        # Importar clases de tests unitarios
        from tests.unit.test_contract_models import (
            TestContractModel, TestContractServicioModel, TestContractAnexoModel
        )
        from tests.unit.test_contract_financial_calculations import (
            TestContractFinancialCalculations, TestContractFinancialConstraints, 
            TestServiceFinancialOperations
        )
        from tests.unit.test_contract_validation import (
            TestContractValidation, TestContractServicioValidation,
            TestContractAnexoValidation, TestBusinessLogicValidation
        )
        
        # Agregar tests de modelos
        suite.addTest(unittest.makeSuite(TestContractModel))
        suite.addTest(unittest.makeSuite(TestContractServicioModel))
        suite.addTest(unittest.makeSuite(TestContractAnexoModel))
        
        # Agregar tests financieros
        suite.addTest(unittest.makeSuite(TestContractFinancialCalculations))
        suite.addTest(unittest.makeSuite(TestContractFinancialConstraints))
        suite.addTest(unittest.makeSuite(TestServiceFinancialOperations))
        
        # Agregar tests de validación
        suite.addTest(unittest.makeSuite(TestContractValidation))
        suite.addTest(unittest.makeSuite(TestContractServicioValidation))
        suite.addTest(unittest.makeSuite(TestContractAnexoValidation))
        suite.addTest(unittest.makeSuite(TestBusinessLogicValidation))
    
    def _add_integration_tests(self, suite):
        """Agrega tests de integración"""
        self.logger.info("Agregando tests de integración")
        
        # Importar clases de tests de integración
        from tests.integration.test_contract_workflows import TestContractWorkflows
        from tests.integration.test_contract_reports import TestContractReports, TestContractWordTemplate
        from tests.integration.test_multicompany_validation import TestMulticompanyValidation, TestMulticompanySecurity
        
        # Agregar tests de workflows
        suite.addTest(unittest.makeSuite(TestContractWorkflows))
        
        # Agregar tests de reportes
        suite.addTest(unittest.makeSuite(TestContractReports))
        suite.addTest(unittest.makeSuite(TestContractWordTemplate))
        
        # Agregar tests multiempresa
        suite.addTest(unittest.makeSuite(TestMulticompanyValidation))
        suite.addTest(unittest.makeSuite(TestMulticompanySecurity))
    
    def _report_results(self, result):
        """Reporta resultados de los tests"""
        self.logger.info("=== REPORTE DE TESTS ===")
        self.logger.info(f"Tests ejecutados: {result.testsRun}")
        self.logger.info(f"Errores: {len(result.errors)}")
        self.logger.info(f"Fallos: {len(result.failures)}")
        
        if result.errors:
            self.logger.error("ERRORES:")
            for test, error in result.errors:
                self.logger.error(f"- {test}: {error}")
        
        if result.failures:
            self.logger.error("FALLOS:")
            for test, failure in result.failures:
                self.logger.error(f"- {test}: {failure}")
        
        success_rate = ((result.testsRun - len(result.errors) - len(result.failures)) / result.testsRun * 100) if result.testsRun > 0 else 0
        self.logger.info(f"Tasa de éxito: {success_rate:.2f}%")
        
        if result.wasSuccessful():
            self.logger.info("✅ TODOS LOS TESTS PASARON")
        else:
            self.logger.error("❌ ALGUNOS TESTS FALLARON")
    
    def run_specific_test_category(self, category):
        """Ejecuta tests de una categoría específica"""
        self.logger.info(f"Ejecutando tests de categoría: {category}")
        
        suite = unittest.TestSuite()
        
        if category == "unit":
            self._add_unit_tests(suite)
        elif category == "integration":
            self._add_integration_tests(suite)
        elif category == "models":
            from tests.unit.test_contract_models import TestContractModel, TestContractServicioModel, TestContractAnexoModel
            suite.addTest(unittest.makeSuite(TestContractModel))
            suite.addTest(unittest.makeSuite(TestContractServicioModel))
            suite.addTest(unittest.makeSuite(TestContractAnexoModel))
        elif category == "financial":
            from tests.unit.test_contract_financial_calculations import TestContractFinancialCalculations, TestContractFinancialConstraints, TestServiceFinancialOperations
            suite.addTest(unittest.makeSuite(TestContractFinancialCalculations))
            suite.addTest(unittest.makeSuite(TestContractFinancialConstraints))
            suite.addTest(unittest.makeSuite(TestServiceFinancialOperations))
        elif category == "validation":
            from tests.unit.test_contract_validation import TestContractValidation, TestContractServicioValidation, TestContractAnexoValidation, TestBusinessLogicValidation
            suite.addTest(unittest.makeSuite(TestContractValidation))
            suite.addTest(unittest.makeSuite(TestContractServicioValidation))
            suite.addTest(unittest.makeSuite(TestContractAnexoValidation))
            suite.addTest(unittest.makeSuite(TestBusinessLogicValidation))
        elif category == "workflows":
            from tests.integration.test_contract_workflows import TestContractWorkflows
            suite.addTest(unittest.makeSuite(TestContractWorkflows))
        elif category == "reports":
            from tests.integration.test_contract_reports import TestContractReports, TestContractWordTemplate
            suite.addTest(unittest.makeSuite(TestContractReports))
            suite.addTest(unittest.makeSuite(TestContractWordTemplate))
        elif category == "multicompany":
            from tests.integration.test_multicompany_validation import TestMulticompanyValidation, TestMulticompanySecurity
            suite.addTest(unittest.makeSuite(TestMulticompanyValidation))
            suite.addTest(unittest.makeSuite(TestMulticompanySecurity))
        else:
            raise ValueError(f"Categoría de test no reconocida: {category}")
        
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        self._report_results(result)
        return result


def run_contract_tests():
    """Función principal para ejecutar tests"""
    suite = ContractTestSuite()
    return suite.run_all_tests()


def run_unit_tests():
    """Ejecuta solo tests unitarios"""
    suite = ContractTestSuite()
    return suite.run_specific_test_category("unit")


def run_integration_tests():
    """Ejecuta solo tests de integración"""
    suite = ContractTestSuite()
    return suite.run_specific_test_category("integration")


def run_model_tests():
    """Ejecuta tests de modelos"""
    suite = ContractTestSuite()
    return suite.run_specific_test_category("models")


def run_financial_tests():
    """Ejecuta tests financieros"""
    suite = ContractTestSuite()
    return suite.run_specific_test_category("financial")


def run_validation_tests():
    """Ejecuta tests de validación"""
    suite = ContractTestSuite()
    return suite.run_specific_test_category("validation")


def run_workflow_tests():
    """Ejecuta tests de workflows"""
    suite = ContractTestSuite()
    return suite.run_specific_test_category("workflows")


def run_report_tests():
    """Ejecuta tests de reportes"""
    suite = ContractTestSuite()
    return suite.run_specific_test_category("reports")


def run_multicompany_tests():
    """Ejecuta tests multiempresa"""
    suite = ContractTestSuite()
    return suite.run_specific_test_category("multicompany")


if __name__ == '__main__':
    # Configurar logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    # Ejecutar todos los tests
    print("=== SUITE DE PRUEBAS PARA CONTRATOS ===")
    run_contract_tests()