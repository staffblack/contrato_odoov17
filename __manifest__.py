# -*- coding: utf-8 -*-
{
    'name': 'Gestión de Contratos de Servicios Profesionales',
    'version': '17.0.1.0.0',
    'category': 'Contract',
    'summary': 'Sistema completo de gestión de contratos de prestación de servicios profesionales',
    'description': """
Sistema de Gestión de Contratos
================================

Este módulo proporciona una solución completa para la gestión de contratos de prestación 
de servicios profesionales en Odoo v17.

Características principales:
--------------------------
* Gestión completa del ciclo de vida de contratos
* Vinculación nativa con órdenes de venta
* Gestión detallada de servicios y anexos
* Cálculos automáticos de montos e impuestos
* Flujo de estados y aprobaciones
* Generación de documentos PDF
* Seguimiento de vencimientos
* Portal de cliente integrado

Beneficios:
----------
* Proceso estandarizado de contratos
* Reducción de errores manuales
* Mejora en la gestión de servicios
* Control de calidad y cumplimiento
* Reportes y análisis avanzados
* Integración con módulos estándar de Odoo

Casos de uso:
------------
* Servicios de asesoría académica
* Consultoría profesional
* Servicios educativos
* Asesoría técnica
* Servicios de capacitación

Tecnologías:
-----------
* Odoo 17
* Python 3.8+
* PostgreSQL
* XML/HTML para vistas
* JavaScript para interfaz

""",
    'author': 'Desarrollo Personalizado',
    'license': 'LGPL-3',
    'website': '',
    'sequence': 16,
    'depends': [
        'base',
        'sale',
        'account',
        'mail',
        'portal',
        'web',
        'uom',
        'product',
    ],
    'data': [
        # Security
        'security/ir.model.access.csv',
        
        # Views
        'views/contract_views_new.xml',
        'views/contract_servicio_views.xml',
        'views/contract_anexo_views.xml',
        'views/res_partner_views.xml',
        
        # Reports
        'reports/contract_report.xml',
        'reports/contract_template.xml',
        
        # Data
        'data/contract_sequence.xml',
        'data/contract_payment_terms.xml',
        'data/contract_mail_templates.xml',
        
        # Workflow
        'workflow/contract_workflow.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'contract/static/src/js/contract_kanban.js',
            'contract/static/src/css/contract.css',
        ],
        'web.assets_frontend': [
            'contract/static/src/js/contract_portal.js',
        ],
    },
    'demo': [
        'demo/contract_demo.xml',
        'demo/partner_demo.xml',
        'demo/product_demo.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': True,
    'external_dependencies': {
        'python': ['python-docx'],  # Para generación de documentos Word
        'bin': [],
    },
    'images': ['static/description/icon.png'],
    'price': 99.00,
    'currency': 'EUR',
    'qweb': True,
    'post_init_hook': 'post_init_hook',
    'pre_init_hook': 'pre_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'certificate': '',
}

# Configuración post-instalación
def post_init_hook(cr, registry):
    """Ejecutar acciones después de la instalación del módulo"""
    from odoo import api, SUPERUSER_ID
    
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    # Configurar secuencia de contratos si no existe
    if not env['ir.sequence'].search([('code', '=', 'contract.contract')]):
        env['ir.sequence'].create({
            'name': 'Contratos',
            'code': 'contract.contract',
            'prefix': 'CON',
            'padding': 6,
            'number_next': 1,
            'number_increment': 1,
            'use_date_range': True,
        })
    
    # Crear términos de pago por defecto
    payment_terms = [
        {
            'name': '50% al firmar, 50% al entregar',
            'line_ids': [
                (0, 0, {
                    'value': 'percent',
                    'value_amount': 50,
                    'days': 0,
                }),
                (0, 0, {
                    'value': 'percent', 
                    'value_amount': 50,
                    'days': 30,
                }),
            ]
        },
        {
            'name': 'Pago completo al contratar',
            'line_ids': [
                (0, 0, {
                    'value': 'percent',
                    'value_amount': 100,
                    'days': 0,
                }),
            ]
        },
    ]
    
    for term_data in payment_terms:
        existing = env['account.payment.term'].search([
            ('name', '=', term_data['name'])
        ])
        if not existing:
            env['account.payment.term'].create(term_data)

def pre_init_hook(cr):
    """Ejecutar acciones antes de la instalación del módulo"""
    # Verificar dependencias
    cr.execute("""
        SELECT name FROM ir_module_module 
        WHERE name IN ('sale', 'account', 'mail', 'portal') 
        AND state IN ('installed', 'to install', 'to upgrade')
    """)
    
    required_modules = [row[0] for row in cr.fetchall()]
    missing_modules = set(['sale', 'account', 'mail', 'portal']) - set(required_modules)
    
    if missing_modules:
        raise Exception(f'Módulos requeridos no instalados: {", ".join(missing_modules)}')

def uninstall_hook(cr, registry):
    """Ejecutar acciones al desinstalar el módulo"""
    from odoo import api, SUPERUSER_ID
    
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    # Limpiar actividades relacionadas
    env['mail.activity'].search([
        ('res_model', '=', 'contract.contract')
    ]).unlink()
    
    # Opcional: mantener datos o eliminar según política
    # env['contract.contract'].search([]).unlink()