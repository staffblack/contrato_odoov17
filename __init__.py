# -*- coding: utf-8 -*-

from . import models

# Configuración del módulo
def _auto_install_dependencies():
    """Verifica e instala dependencias automáticas"""
    return True

# Información del módulo
def _get_module_info():
    return {
        'name': 'Gestión de Contratos de Servicios Profesionales',
        'version': '17.0.1.0.0',
        'category': 'Contract',
        'author': 'Desarrollo Personalizado',
        'license': 'LGPL-3',
    }