#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
from setuptools import setup, find_packages

# Configuración del paquete
PACKAGE_NAME = 'contract_word'
PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))

# Leer archivo README
with open(os.path.join(PACKAGE_DIR, 'README.md'), encoding='utf-8') as f:
    README = f.read()

# Leer archivo de dependencias
def read_requirements():
    """Leer archivo de requerimientos"""
    req_file = os.path.join(PACKAGE_DIR, 'requirements.txt')
    if os.path.exists(req_file):
        with open(req_file, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return []

# Configuración de metadatos
setup(
    name=PACKAGE_NAME,
    version='15.0.1.0.0',
    description='Generador automático de contratos de prestación de servicios en formato Word para Odoo',
    long_description=README,
    long_description_content_type='text/markdown',
    author='Centro de Ayuda Académica Profesional',
    author_email='ayudaacademicapersonalizada@gmail.com',
    url='https://www.centroayudaacademica.com',
    license='LGPL-3',
    
    # Clasificación
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: GNU Lesser General Public License v3 (LGPLv3)',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Topic :: Office/Business',
        'Topic :: Office/Business :: Financial :: Investment',
        'Topic :: Office/Business :: Financial :: Point-Of-Sale',
        'Topic :: Office/Business :: Financial :: Spreadsheet',
        'Topic :: Software Development :: Libraries :: Application Frameworks',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: System :: Systems Administration',
        'Topic :: Text Processing :: General',
        'Topic :: Text Processing :: Indexing',
        'Topic :: Text Processing :: Linguistic',
    ],
    
    # Paquetes
    packages=find_packages(exclude=['tests', 'tests.*']),
    include_package_data=True,
    package_data={
        PACKAGE_NAME: [
            'wizards/*.py',
            'wizards/*.xml',
            'data/*.xml',
            'security/*.csv',
            'demo/*.xml',
            'static/src/js/*.js',
            'static/src/css/*.css',
            '*.md',
            '*.txt',
        ],
    },
    
    # Dependencias
    python_requires='>=3.8',
    install_requires=[
        'odoo>=15.0',
        'python-docx>=0.8.11',
    ] + read_requirements(),
    
    # Dependencias de desarrollo
    extras_require={
        'dev': [
            'pytest>=6.0',
            'pytest-cov>=2.0',
            'pytest-mock>=3.0',
            'black>=21.0',
            'flake8>=4.0',
            'mypy>=0.900',
        ],
        'docs': [
            'sphinx>=4.0',
            'sphinx-rtd-theme>=1.0',
        ],
    },
    
    # Scripts y comandos
    entry_points={
        'console_scripts': [
            f'{PACKAGE_NAME}=contract_word.main:main',
        ],
    },
    
    # Datos de proyecto
    project_urls={
        'Bug Reports': 'https://github.com/centro-ayuda-academica/contract-word/issues',
        'Source': 'https://github.com/centro-ayuda-academica/contract-word',
        'Documentation': 'https://contract-word.readthedocs.io/',
        'Support': 'ayudaacademicapersonalizada@gmail.com',
    },
    
    # Palabras clave
    keywords=[
        'odoo',
        'contract',
        'word',
        'docx',
        'document',
        'generator',
        'wizard',
        'pdf',
        'print',
        'document-generation',
        'contract-management',
        'business',
        'automation',
        'spa',
        'spanish',
        'ecuador',
        'academic',
        'services',
    ],
    
    # Información adicional
    zip_safe=False,
    platforms=['any'],
    
    # Configuración de datos
    namespace_packages=['odoo_addon'],
    
    # Configuración de tests
    test_suite='tests',
    tests_require=[
        'pytest>=6.0',
        'pytest-cov>=2.0',
    ],
)

# Configuración post-instalación
def post_install():
    """Ejecutar después de la instalación"""
    print("""
    ✅ Generador de Contratos Word instalado exitosamente
    
    📋 Próximos pasos:
    1. Reiniciar el servidor de Odoo
    2. Actualizar lista de aplicaciones
    3. Instalar el módulo desde Apps
    4. Configurar permisos de usuario
    
    🆘 Soporte:
    📧 ayudaacademicapersonalizada@gmail.com
    🌐 https://www.centroayudaacademica.com
    
    📚 Documentación:
    📖 README.md para guía completa
    🔧 Configuración en data/ir_sequence_data.xml
    """)

if __name__ == '__main__':
    post_install()