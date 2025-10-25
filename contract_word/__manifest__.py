{
    'name': 'Generador de Contratos Word',
    'version': '15.0.1.0.0',
    'category': 'Contract',
    'summary': 'Generador automático de contratos de prestación de servicios en formato Word',
    'description': '''
Generador de Contratos Word para Odoo
=====================================

Este módulo permite generar automáticamente contratos de prestación de servicios 
en formato Word (.docx) usando datos ingresados a través de un wizard intuitivo.

Características principales:
---------------------------

1. **Wizard Intuitivo**: Interfaz paso a paso para completar todos los datos necesarios
2. **Generación Automática**: Crea documentos Word profesionales automáticamente
3. **Plantilla Personalizable**: Usa la plantilla estándar del Centro de Ayuda Académica Profesional
4. **Validación de Datos**: Validación en tiempo real de información ingresada
5. **Cálculos Automáticos**: Calcula automáticamente pagos y fechas
6. **Descarga Directa**: Descarga inmediata del documento generado

Funcionalidades:
----------------

- Datos del contratante (nombre, cédula, fechas)
- Descripción detallada del objeto del contrato
- Servicios contratados y especificaciones técnicas
- Información financiera (honorarios, anticipo, pago final)
- Vista previa antes de generar el documento
- Información bancaria del contratado
- Numeración automática de contratos
- Validación de cédula ecuatoriana
- Contador de palabras en textareas
- Notificaciones en tiempo real
- Interfaz responsive

Campos del contrato:
-------------------

1. **Datos del Contratante**
   - Nombre completo
   - Cédula de identidad (validación automática)
   - Fechas de inicio y fin del contrato

2. **Servicios Contratados**
   - Objeto del contrato
   - Descripción detallada de servicios
   - Especificaciones técnicas adicionales

3. **Información Financiera**
   - Honorarios totales
   - Anticipo (50% por defecto)
   - Pago final (calculado automáticamente)
   - Información bancaria completa

4. **Vista Previa**
   - Resumen de todos los datos ingresados
   - Botón de generación directa

Estructura del documento generado:
---------------------------------

- Encabezado con número de contrato
- Cláusulas estándar del contrato de prestación de servicios:
  - Comparecientes
  - Antecedentes
  - Objeto del contrato
  - Obligaciones de ambas partes
  - Precio y forma de pago
  - Declaraciones
  - Confidencialidad
  - Tiempo de ejecución
  - Ratificación
  - Jurisdicción
- Firmas de ambas partes
- Anexo con especificaciones técnicas

Integración:
-----------

- Compatible con Odoo 15.0
- Integración completa con el sistema de contratos
- Manejo de archivos binarios para descarga
- Secuencias automáticas para numeración
- Vistas responsive y móviles

Uso:
----

1. Acceder al menú "Generador de Contratos"
2. Completar los datos en cada pestaña del wizard
3. Revisar la vista previa
4. Generar y descargar el documento Word automáticamente

Tecnologías utilizadas:
----------------------

- Python con python-docx para generación de documentos
- JavaScript para interfaz de usuario
- CSS responsive para diseño moderno
- Validaciones en tiempo real
- AJAX para comunicación con el servidor

Este módulo está diseñado para ser intuitivo y eficiente, 
permitiendo generar contratos profesionales en minutos.
''',
    'author': 'Centro de Ayuda Académica Profesional',
    'depends': ['base', 'web'],
    'data': [
        'wizards/contract_wizard_view.xml',
        'data/ir_sequence_data.xml',
        'security/ir.model.access.csv',
    ],
    'assets': {
        'web.assets_backend': [
            'contract_word/static/src/css/contract_wizard.css',
            'contract_word/static/src/js/contract_word.js',
        ],
    },
    'demo': [
        'demo/contract_demo.xml',
    ],
    'license': 'LGPL-3',
    'application': True,
    'installable': True,
    'auto_install': False,
    'external_dependencies': {
        'python': ['python-docx', 'base64', 'io'],
    },
    'images': ['static/description/banner.png'],
    'price': 299.00,
    'currency': 'USD',
    'sequence': 100,
    'website': 'https://www.centroayudaacademica.com',
    'support': 'ayudaacademicapersonalizada@gmail.com',
    'contributors': [
        'Centro de Ayuda Académica Profesional <ayudaacademicapersonalizada@gmail.com>',
    ],
    'maintainers': [
        'Centro de Ayuda Académica Profesional',
    ],
    'meta': {
        'license': 'LGPL-3',
        'author': 'Centro de Ayuda Académica Profesional',
        'version': '15.0.1.0.0',
        'complexity': 'Medium',
        'description': 'Generador automático de contratos de prestación de servicios en formato Word',
    },
    'post_init_hook': 'post_init_sync',
    'uninstall_hook': 'uninstall_remove_data',
}