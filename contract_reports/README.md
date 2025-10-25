# Reportes QWeb para Contratos de Servicios Profesionales

## Descripción del Módulo

Este módulo implementa reportes QWeb para generar PDFs profesionales de contratos de servicios profesionales, basado en la plantilla de contrato analizada. Es compatible con Odoo v17 y proporciona un sistema completo de gestión de contratos.

## Características Principales

- **Generación de PDF profesional** usando QWeb
- **Plantilla dinámica** con todos los campos del contrato
- **Gestión de cronogramas de pago** 
- **Múltiples cuentas bancarias**
- **Seguimiento de estados** del contrato
- **Firmas digitales** de las partes
- **Diseño profesional** compatible con estándares legales

## Estructura del Módulo

```
contract_reports/
├── __manifest__.py
├── __init__.py
├── models/
│   ├── __init__.py
│   └── contract.py          # Modelo principal de contrato
├── views/
│   └── contract_views.xml   # Vistas del formulario
├── reports/
│   ├── __init__.py
│   ├── contract_report.py   # Controlador del reporte
│   └── contract_report.xml  # Plantilla QWeb
├── data/
│   └── contract_data.xml    # Datos (sequence, report action)
└── static/
    └── src/
        └── css/
            └── contract_report.css
```

## Campos Implementados

### Información de la Empresa/Contratado
- Nombre de la empresa
- Representante legal
- Cédula de identidad del representante
- RUC de la empresa
- Autorización SRI
- Cargo en la empresa

### Información del Cliente/Contratante
- Nombre completo del cliente
- Cédula de identidad del cliente
- Partner (opcional para mayor integración)

### Información de Servicios
- Área de servicio
- Objeto del servicio
- Detalles del servicio
- Especificaciones técnicas

### Información Financiera
- Monto total del contrato
- Moneda (USD por defecto)
- Cronograma de pagos
- Múltiples cuentas bancarias

### Fechas Importantes
- Fecha del contrato
- Fecha de inicio
- Fecha de finalización
- Período de correcciones

### Cláusulas Legales
- Cláusula de confidencialidad
- Cláusula de jurisdicción
- Observaciones adicionales

## Funcionalidades del Reporte PDF

### 1. Encabezado Profesional
- Título del contrato con numeración automática
- Formato profesional y limpio

### 2. Secciones Principales
- **PRIMERA: COMPARECIENTES** - Datos de ambas partes
- **SEGUNDA: ANTECEDENTES** - Contexto del contrato
- **TERCERA: OBJETO DEL CONTRATO** - Descripción de servicios
- **QUINTA: PRECIO Y FORMA DE PAGO** - Información financiera detallada
- **OCTAVA: TIEMPO DE EJECUCIÓN** - Fechas y plazos
- **SÉPTIMA: CONFIDENCIALIDAD** - Cláusula de confidencialidad
- **DECIMA: JURISDICCIÓN** - Cláusula de arbitraje

### 3. Tablas Dinámicas
- **Cronograma de Pagos**: Muestra todas las cuotas programadas
- **Cuentas Bancarias**: Lista todas las cuentas disponibles

### 4. Firmas Digitales
- Espacios para firmas de ambas partes
- Información de identificación completa
- Fecha y lugar de firma

### 5. Estilos Profesionales
- Fuente Times New Roman para legibilidad legal
- Márgenes apropiados para impresión
- Colores corporativos (azul)
- Diseño responsive para diferentes tamaños

## Instalación y Uso

### Instalación
1. Colocar el módulo en la carpeta `addons` de Odoo
2. Actualizar la lista de aplicaciones
3. Instalar el módulo desde Apps

### Uso
1. **Crear Contrato**: Ir a Contratos > Contratos de Servicios
2. **Llenar Datos**: Completar todos los campos obligatorios
3. **Generar PDF**: Usar el botón "Print Contract"
4. **Seguimiento**: Usar los estados para gestionar el ciclo de vida

### Campos Obligatorios
- Número de contrato (auto-generado)
- Empresa/Contratado y su representante
- Cliente/Contratante
- Área de servicio
- Objeto del servicio
- Monto total
- Fechas de inicio y fin
- Al menos una cuenta bancaria

## Compatibilidad

- **Odoo**: v17
- **Python**: 3.8+
- **QWeb**: Compatible con engine de reportes nativo
- **Monedas**: Soporte multi-moneda (USD por defecto)

## Personalización

### Modificar Plantilla
Editar `/reports/contract_report.xml` para personalizar:
- Estructura del documento
- Campos mostrados
- Formato y estilos

### Agregar Campos
1. Agregar campo al modelo `contract.py`
2. Incluir en vista `contract_views.xml`
3. Usar en plantilla `contract_report.xml`

### Cambiar Estilos
Modificar `/static/src/css/contract_report.css` para:
- Colores corporativos
- Tipografías
- Márgenes y espaciado

## Ejemplo de Datos

El módulo incluye sequence automático para numeración: `NYYYYMMDD######`

- N20251026000001 = Primer contrato del 26/10/2025
- N20251026000002 = Segundo contrato del 26/10/2025

## Soporte y Mantenimiento

- El módulo es modular y extensible
- Documentación de código en español
- Estructura clara y mantenible
- Compatible con mejores prácticas de Odoo

## Licencia

LGPL-3 (Licencia Pública General Menor de GNU)
