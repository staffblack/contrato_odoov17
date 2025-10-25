{
    'name': 'Contract Professional Services Reports',
    'version': '17.0.1.0.0',
    'category': 'Contract Management',
    'sequence': 16,
    'summary': 'Generate professional service contracts with PDF reports',
    'description': '''
        Contract Professional Services Module
        ====================================
        
        This module allows to manage professional service contracts and generate PDF reports.
        
        Features:
        - Professional contract management
        - PDF report generation using QWeb
        - Payment schedule management
        - Multiple bank account support
        - Contract status tracking
    ''',
    'author': 'Contract Reports Team',
    'depends': ['base', 'mail'],
    'data': [
        'data/contract_data.xml',
        'views/contract_views.xml',
        'reports/contract_report.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'contract_reports/static/src/css/contract_report.css',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}
