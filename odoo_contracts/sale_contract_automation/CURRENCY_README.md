# Módulo de Gestión de Monedas y Cálculos

## Descripción General

Este módulo proporciona funcionalidades avanzadas para la gestión de monedas y cálculos automáticos en contratos de venta, incluyendo:

- **Conversión automática de USD a moneda local**
- **Desglose de pagos por etapas configurables**
- **Cálculo de subtotales y totales con impuestos**
- **Formateo de montos en texto (español)**
- **Integración completa con el sistema de monedas de Odoo**

## Características Principales

### 1. Conversión Automática de Monedas

- Conversión automática desde USD a cualquier moneda soportada por Odoo
- Integración con tasas de cambio del sistema de Odoo
- Soporte para actualización manual de tasas
- Validación de tasas de cambio válidas

### 2. Desglose de Pagos por Etapas

- Configuración flexible de porcentajes por etapa
- Cálculo automático de montos por etapa
- Soporte para múltiples esquemas de pago:
  - **Estándar**: 50% firma / 50% entrega
  - **Premium**: 30% firma / 70% entrega  
  - **Express**: 75% firma / 25% entrega
  - **Personalizado**: Cualquier combinación de porcentajes

### 3. Cálculo de Impuestos

- Integración automática con posiciones fiscales de Odoo
- Cálculo de impuestos sobre subtotales
- Soporte para múltiples impuestos por posición fiscal
- Totales calculados automáticamente

### 4. Formateo en Texto

- Conversión de números a texto en español
- Soporte para monedas internacionales y latinoamericanas
- Formateo automático de enteros y decimales
- Pluralización correcta de nombres de moneda

### 5. Integración con Odoo

- Compatible con el sistema de monedas de Odoo
- Uso de tasas de cambio nativas de Odoo
- Integración con contratos de venta existentes
- Soporte multiempresa

## Instalación y Configuración

### Requisitos Previos

- Odoo 17.0+
- Módulo `sale_contract_automation` instalado
- Monedas configuradas en Odoo (Configuración > Monedas)

### Instalación

1. Instalar el módulo desde la aplicación de Odoo
2. Verificar permisos de usuario para `sale.contract.currency`
3. Configurar tasas de cambio en Odoo (si no existen)

### Configuración Básica

1. **Monedas**: Configurar monedas en `Configuración > Monedas`
2. **Tasas de cambio**: Establecer tasas en `Contabilidad > Tasas de cambio`
3. **Impuestos**: Configurar impuestos en `Contabilidad > Impuestos`
4. **Posiciones fiscales**: Configurar en `Ventas > Configuración > Posiciones fiscales`

## Uso del Módulo

### Crear un Cálculo de Moneda

1. Ir a **Ventas > Contratos de Venta**
2. Abrir un contrato existente o crear uno nuevo
3. Ir a la pestaña **"Gestión de Monedas"**
4. Hacer clic en **"Agregar Cálculo"**
5. Completar los campos:
   - **Descripción**: Nombre del cálculo
   - **Moneda origen**: USD (automático)
   - **Moneda destino**: Seleccionar moneda local
   - **Monto USD**: Cantidad en dólares
   - **Porcentajes por etapa**: Configurar distribución de pagos
6. Hacer clic en **"Calcular Todo"**

### Funcionalidades Disponibles

#### Vista de Formulario

- **Conversión automática**: Se ejecuta al guardar
- **Actualización de tasas**: Botón para refrescar tasas de cambio
- **Cálculos en tiempo real**: Actualización automática de montos
- **Cronograma de pagos**: Visualización clara de etapas

#### Vista de Lista

- **Estado de cálculos**: Indicadores visuales de completitud
- **Acciones rápidas**: Botones para calcular y actualizar
- **Filtrado**: Por contrato, moneda, fecha, etc.

#### Vista Kanban

- **Dashboard visual**: Vista de tarjetas con información clave
- **Estados**: Indicadores de cálculos completados/pendientes
- **Acciones directas**: Desde cada tarjeta

### Ejemplos de Uso

#### Ejemplo 1: Contrato Internacional (USD a EUR)
```
Monto USD: $50,000.00
Tasa EUR: 0.85
Monto EUR: €42,500.00

Etapa 1 (50%): €21,250.00
Etapa 2 (50%): €21,250.00

Texto: "Cuarenta y dos mil quinientos euros"
```

#### Ejemplo 2: Contrato Regional (USD a COP)
```
Monto USD: $25,000.00
Tasa COP: 4,800.00
Monto COP: $120,000,000.00

Etapa 1 (60%): $72,000,000.00
Etapa 2 (40%): $48,000,000.00

Texto: "Ciento veinte millones de pesos"
```

#### Ejemplo 3: Contrato Premium (USD a MXN)
```
Monto USD: $100,000.00
Tasa MXN: 17.50
Monto MXN: $1,750,000.00

Etapa 1 (30%): $525,000.00
Etapa 2 (70%): $1,225,000.00

Texto: "Un millón setecientos cincuenta mil pesos"
```

## APIs y Métodos

### Métodos Principales

#### `action_calculate_all()`
Ejecuta todos los cálculos automáticamente:
- Obtiene tasa de cambio
- Convierte moneda
- Calcula impuestos
- Desglosa por etapas
- Formatea en texto

#### `_number_to_words(amount, currency_name)`
Convierte números a texto en español con soporte para múltiples monedas.

#### `get_payment_schedule()`
Retorna cronograma detallado de pagos con fechas estimadas.

#### `action_update_exchange_rate()`
Actualiza la tasa de cambio desde el sistema de Odoo.

### Mixin para Contratos

El módulo incluye `contract.currency.mixin` que proporciona:
- Campos calculados para totales
- Acciones para recalcular monedas
- Integración con modelos de contrato existentes

## Configuración Avanzada

### Personalización de Monedas

Para agregar soporte para nuevas monedas, modificar:
- `_get_currency_words()` en `currency.py`
- Datos de demostración en `currency_demo.xml`

### Configuración de Impuestos

Los impuestos se calculan automáticamente basado en:
- Posición fiscal del contrato
- Impuestos configurados en Odoo
- Porcentajes de impuestos vigentes

### Gestión de Tasas de Cambio

Las tasas se obtienen desde:
1. **Tasas existentes** en Odoo (más recientes a la fecha)
2. **Tasa manual** (si no hay tasas automáticas)
3. **Actualización manual** mediante botón

## Troubleshooting

### Problemas Comunes

#### Error: "No se pudo obtener tasa de cambio"
**Solución**: Configurar tasas de cambio en Odoo o ingresar tasa manualmente

#### Error: "Error en cálculos"
**Solución**: Verificar que todos los campos estén completos y las tasas sean válidas

#### Montos en texto incorrectos
**Solución**: Verificar configuración de moneda en `_get_currency_words()`

### Logs del Sistema

Los cálculos generan logs detallados en:
```
odoo.tools.convert: Error en cálculo de moneda: [mensaje]
```

## Integración con Otros Módulos

### Módulos Requeridos
- `base`: Funcionalidad básica de Odoo
- `sale`: Gestión de ventas
- `sale_management`: Contratos de venta
- `account`: Contabilidad y monedas
- `res_currency`: Sistema de monedas

### Módulos Opcionales
- `account_analytic_default`: Cuentas analíticas
- `mail`: Notificaciones
- `web`: Interfaz web

## Actualizaciones y Mantenimiento

### Versionado
- Versión actual: 1.0.0
- Compatibilidad: Odoo 17.0+

### Backup
- Los cálculos se almacenan en la base de datos
- Respaldar antes de actualizaciones importantes

### Testing
- Ejecutar tests en `tests/test_currency.py`
- Validar conversiones con tasas de cambio conocidas
- Probar formateo en texto con múltiples monedas

## Soporte y Contribución

Para reportar bugs o solicitar funcionalidades:
1. Crear issue en el repositorio del módulo
2. Incluir logs y configuración del sistema
3. Proporcionar datos de ejemplo para reproducir

### Contribución
Las contribuciones son bienvenidas mediante pull requests siguiendo las convenciones de código de Odoo.