{
    'name': 'Automatización de Contratos de Venta',
    'version': '17.0.1.0.0',
    'category': 'Sale/Contract Management',
    'summary': 'Gestión automática de contratos de venta con conversión de monedas y cálculos por etapas',
    'description': """
        Módulo para la automatización de contratos de venta en Odoo 17
        ============================================================
        
        Características principales:
        * Gestión automática de contratos recurrentes
        * Generación automática de facturas
        * Configuración multiempresa
        * Compatibilidad Community y Enterprise
        * Plantillas de contrato personalizadas
        * Seguimiento de renovaciones
        * Reportes automáticos
        * Gestión de monedas y conversiones automáticas
        * Desglose de pagos por etapas (50% firma, 50% entrega)
        * Cálculo de subtotales y totales con impuestos
        * Formateo de montos en texto
        * Integración con sistema de monedas de Odoo
        
        Dependencias:
        * sale: Para gestión de ventas
        * sale_management: Para contratos de venta
        * account: Para facturación
        * account_analytic_default: Para cuentas analíticas
        * mail: Para comunicación y notificaciones
        * web: Para interfaz web
    """,
    'author': 'Odoo Team',
    'website': 'https://www.odoo.com',
    'license': 'LGPL-3',
    'priority': 16,
    'auto_install': False,
    'application': True,
    'installable': True,
    
    # Dependencias del core
    'depends': [
        'base',
        'sale',
        'sale_management',
        'account',
        'account_analytic_default',
        'mail',
        'web',
        'portal',
    ],
    
    # Dependencias opcionales (Enterprise)
    'external_dependencies': [
        {'python': ['pyPDF2', 'reportlab']},
    ],
    
    # Datos de demostración
    'demo': [
        'demo/contract_demo.xml',
        'demo/currency_demo.xml',
    ],
    
    # Datos que se instalan siempre
    'data': [
        'security/ir.model.access.csv',
        'security/sale_contract_automation_security.xml',
        'security/ir.rule.xml',
        'data/cron.xml',
        'data/contract_templates.xml',
        'data/mail_templates.xml',
        'views/sale_contract_views.xml',
        'views/contract_template_views.xml',
        'views/contract_automation_views.xml',
        'views/currency_views.xml',
        'views/menu_views.xml',
        'report/contract_report_views.xml',
        'report/contract_templates.xml',
        'wizards/contract_creation_wizard_views.xml',
        'wizards/contract_renewal_wizard_views.xml',
        'controllers/controllers.xml',
    ],
    
    # Configuración
    'configurator': [
        'data/config_settings.xml',
    ],
    
    # Información sobre el desarrollo
    'maintainer': 'Odoo Development Team',
    'contributors': [
        'Odoo SA <support@odoo.com>',
    ],
    
    # Configuración de la aplicación
    'assets': {
        'web.assets_backend': [
            'sale_contract_automation/static/src/js/contract_automation.js',
            'sale_contract_automation/static/src/css/contract_automation.css',
        ],
        'web.assets_frontend': [
            'sale_contract_automation/static/src/js/portal_contracts.js',
        ],
    },
    
    # Configuración multiempresa
    'company_dependent': True,
    
    # Configuraciones de contexto
    'context': {
        'default_sale_contract_automation_server_action': True,
        'default_sale_contract_automation_mail_auto_subscribe': True,
    },
    
    # Información de actualización
    'images': ['static/description/icon.png'],
    
    # Información sobre bases de datos
    'live_test_url': 'https://runbot.odoo.com',
    
    # Configuración de taxonomía
    'taxes': [
        # Configuración de impuestos por defecto
    ],
}