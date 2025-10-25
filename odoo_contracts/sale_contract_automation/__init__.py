from . import models
from . import controllers
from . import wizards
from . import report

def _post_init(cr, registry):
    """
    Hook para ejecutar después de la inicialización del módulo.
    Configuraciones que deben ejecutarse después de la instalación.
    """
    # Crear configuración por defecto para contratos
    # Configurar reglas de seguridad por defecto
    # Inicializar plantillas de contrato si no existen
    pass

def uninstall(cr, registry):
    """
    Hook para ejecutar al desinstalar el módulo.
    Limpia configuraciones específicas del módulo.
    """
    # Limpiar configuraciones específicas del módulo
    pass

def pre_init_hook(cr, registry):
    """
    Hook para ejecutar antes de la inicialización del módulo.
    Verificaciones previas a la instalación.
    """
    # Verificar dependencias
    # Verificar configuración de base de datos
    pass