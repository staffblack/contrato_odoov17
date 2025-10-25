# Configuración Multiempresa - Módulo de Contratos para Odoo v17

## Introducción

El módulo de Gestión de Contratos de Servicios Profesionales está diseñado para funcionar en entornos multiempresa, permitiendo que diferentes empresas dentro de la misma instancia de Odoo puedan gestionar sus contratos de forma independiente o compartida según las necesidades del negocio.

## Conceptos Multiempresa

### Arquitectura Multiempresa

En un entorno multiempresa:

```
Instancia Odoo Principal
├── Empresa A (Contratos)
├── Empresa B (Contratos)  
├── Empresa C (Contratos)
└── Empresa Matriz (Consolidado)
```

### Principios de Funcionamiento

**Separación de Datos:**
- Cada empresa ve solo sus contratos
- Los datos financieros se segregan
- Reportes por empresa individual

**Compartición Controlada:**
- Servicios compartidos entre empresas
- Plantillas de contrato reutilizables
- Políticas globales aplicadas

**Gestión Centralizada:**
- Configuración unificada
- Reportes consolidados
- Auditoría centralizada

## Configuración Inicial

### Paso 1: Configurar Empresas

#### Crear Empresas en Odoo

**Acceso:**
```
Configuración > Empresas > Empresas
```

**Campos por Empresa:**

```
┌─ Nueva Empresa ─────────────────────────┐
│ Nombre: [Empresa A S.A.]                │
│ Nombre Comercial: [Empresa A]           │
│ RUC: [1234567890001]                    │
│ Representante Legal: [Juan Pérez]       │
│                                          │
│ Dirección:                              │
│ Calle: [Av. Principal 123]              │
│ Ciudad: [Quito]                         │
│ Provincia: [Pichincha]                  │
│ País: [Ecuador]                         │
│                                          │
│ Contacto:                               │
│ Teléfono: [+593 2 1234567]              │
│ Email: [info@empresaa.com]              │
│                                          │
│ [Guardar] [Guardar y Crear Otra]       │
└─────────────────────────────────────────┘
```

#### Configurar Datos Fiscales

**Para cada empresa, configurar:**

1. **Información Tributaria:**
   - RUC/ID Fiscal
   - Régimen fiscal
   - Obligaciones tributarias
   - Representante legal

2. **Direcciones:**
   - Oficina principal
   - Sucursales
   - Direcciones de facturación

3. **Contactos:**
   - Teléfonos principales
   - Emails corporativos
   - Páginas web

### Paso 2: Configurar Secuencias por Empresa

#### Secuencias Independientes

**Acceso:**
```
Configuración > Técnico > Secuencias e Identificadores
```

**Configurar para cada empresa:**

```
┌─ Secuencia Empresa A ───────────────────┐
│ Nombre: [Contratos - Empresa A]         │
│ Código: [contract.contract]             │
│ Compañía: [Empresa A]                   │
│                                          │
│ Configuración:                          │
│ Prefijo: [A-CON]                        │
│ Sufijo: []                              │
│ Longitud: [6]                           │
│ Próximo número: [1]                     │
│                                          │
│ ☑ Aplicar en todas las empresas        │
│ ☑ Usar secuencia por rango de fechas   │
│                                          │
│ Ejemplo: A-CON000001, A-CON000002       │
└─────────────────────────────────────────┘
```

**Ejemplos de Secuencias:**

| Empresa | Prefijo | Ejemplo |
|---------|---------|---------|
| Empresa A | A-CON | A-CON000001 |
| Empresa B | B-CON | B-CON000001 |
| Empresa C | C-CON | C-CON000001 |
| Matriz | M-CON | M-CON000001 |

#### Configuración Avanzada de Secuencias

**Secuencias por Período:**
```
┌─ Configuración Avanzada ───────────────┐
│ Usar secuencia por rango de fechas: ☑  │
│                                          │
│ Períodos:                               │
│ • Año: 2025 → CON2025-XXXXXX           │
│ • Trimestre: Q1-2025 → Q1-2025-XXXXXX │
│ • Mes: ENE-2025 → ENE-2025-XXXXXX     │
│                                          │
│ Reiniciar automáticamente: ☑           │
│ Fecha de reinicio: [31 de Diciembre]   │
└─────────────────────────────────────────┘
```

### Paso 3: Configurar Grupos de Seguridad Multiempresa

#### Grupos de Acceso

**Crear grupos específicos por empresa:**

1. **Contratos Empresa A Usuario:**
   - Acceso a contratos de Empresa A
   - Creación y edición propia
   - Sin acceso a otras empresas

2. **Contratos Empresa A Manager:**
   - Acceso completo Empresa A
   - Configuración de empresa
   - Reportes específicos

3. **Contratos Multiempresa:**
   - Acceso a todas las empresas
   - Reportes consolidados
   - Configuración global

#### Configurar Reglas de Acceso

**Acceso por Empresa:**

```
┌─ Reglas de Acceso ─────────────────────┐
│ Nombre: [Contratos por Empresa]        │
│ Modelo: [contract.contract]            │
│                                  │
│ Condición de lectura:                │
│ company_id = user.company_id          │
│                                  │
│ Condición de escritura:              │
│ company_id = user.company_id AND     │
│ user in ['Contract User', 'Contract Manager'] │
│                                  │
│ Condición de creación:               │
│ company_id = user.company_id          │
│                                  │
│ Condición de eliminación:            │
│ company_id = user.company_id AND     │
│ state = 'draft' AND                  │
│ user == create_uid                   │
└─────────────────────────────────────────┘
```

#### Grupos Globales

**Para usuarios con acceso múltiple:**

```
┌─ Grupo Multiempresa ───────────────────┐
│ Nombre: [Contratos Multiempresa]       │
│                                  │
│ Usuarios:                          │
│ • Director General                  │
│ • Gerente de Operaciones           │
│ • Administrador del Sistema        │
│                                  │
│ Permisos:                          │
│ ☑ Acceso a todas las empresas     │
│ ☑ Reportes consolidados           │
│ ☑ Configuración global            │
│ ☑ Auditoría centralizada          │
└─────────────────────────────────────────┘
```

### Paso 4: Configurar Plantillas por Empresa

#### Plantillas de Contrato

**Crear plantillas específicas:**

```
┌─ Nueva Plantilla - Empresa A ──────────┐
│ Nombre: [Asesoría Académica - Empresa A]│
│ Empresa: [Empresa A]                    │
│                                  │
│ Contenido:                            │
│ • Encabezado con logo Empresa A       │
│ • Datos fiscales correctos            │
│ • Términos legales específicos        │
│ • Formato y colores corporativos      │
│                                  │
│ Variables:                           │
│ • {{company_name}}                    │
│ • {{company_ruc}}                     │
│ • {{company_address}}                 │
│ • {{company_contact}}                 │
│                                  │
│ [Guardar] [Generar Vista Previa]     │
└─────────────────────────────────────────┘
```

#### Plantillas de Email

**Emails automáticos por empresa:**

```
┌─ Plantilla Email - Empresa A ─────────┐
│ Asunto: [Contrato {{contract_number}} - {{company_name}}] │
│                                  │
│ Cuerpo:                             │
│ Estimado/a {{partner_name}},        │
│                                  │
│ Nos complace enviarle el contrato   │
│ {{contract_number}} de {{company_name}}.│
│                                  │
│ [Adjunto: Contrato PDF]            │
│                                  │
│ Saludos cordiales,                 │
│ Equipo {{company_name}}             │
│ {{company_contact}}                │
└─────────────────────────────────────────┘
```

## Configuración de Servicios Multiempresa

### Catálogo de Servicios Compartido

#### Configuración Centralizada

**Servicios Comunes:**
- Servicios que pueden prestar todas las empresas
- Precios estandarizados
- Descripciones uniformes
- Control de calidad centralizado

**Servicios Específicos:**
- Servicios particulares por empresa
- Precios diferenciados
- Especialización por empresa
- Ventaja competitiva

#### Configurar Servicios

```
┌─ Configuración de Servicios ──────────┐
│ Producto: [Asesoría Académica]        │
│                                  │
│ Empresa: [Todas las empresas]        │
│                                  │
│ Precios por Empresa:                 │
│ • Empresa A: $1,000                 │
│ • Empresa B: $1,200                 │
│ • Empresa C: $800                   │
│ • Matriz: $1,500                    │
│                                  │
│ Unidades: [Unidad]                   │
│ Impuesto: [IVA 12%]                  │
│                                  │
│ ☑ Servicios compartidos             │
│ ☑ Precios diferenciados             │
│ ☑ Control centralizado              │
└─────────────────────────────────────────┘
```

### Servicios Específicos por Empresa

#### Configuración Individual

**Para servicios únicos:**

```
┌─ Servicio Específico - Empresa A ─────┐
│ Producto: [Consultoría Estratégica]   │
│ Empresa: [Empresa A]                   │
│                                  │
│ Características:                      │
│ • Especialización sectorial          │
│ • Metodología propia                 │
│ • Equipo certificado                 │
│                                  │
│ Precio: [$2,500]                      │
│ Unidad: [Proyecto]                    │
│                                  │
│ ☑ Solo para Empresa A                │
│ ☑ No visible en otras empresas      │
└─────────────────────────────────────────┘
```

## Configuración Financiera Multiempresa

### Cuentas Contables por Empresa

#### Plan de Cuentas

**Configurar cuentas separadas:**

```
┌─ Cuentas por Empresa ─────────────────┐
│ INGRESOS                               │
│ 4101 - Asesoría - Empresa A           │
│ 4102 - Asesoría - Empresa B           │
│ 4103 - Asesoría - Empresa C           │
│                                  │
│ CUENTAS POR COBRAR                   │
│ 1301 - Clientes - Empresa A          │
│ 1302 - Clientes - Empresa B          │
│ 1303 - Clientes - Empresa C          │
│                                  │
│ BANCOS                                │
│ 1110 - Banco Pichincha - Empresa A    │
│ 1111 - Banco Guayaquil - Empresa B    │
│ 1112 - Banco Pacífico - Empresa C     │
└─────────────────────────────────────────┘
```

#### Configurar en Odoo

**Acceso:**
```
Contabilidad > Configuración > Cuentas Contables
```

**Configuración por Empresa:**
- Crear plan de cuentas específico
- Asignar cuentas a contratos
- Configurar impuestos por empresa
- Definir reglas de facturación

### Términos de Pago por Empresa

#### Términos Personalizados

```
┌─ Términos de Pago - Empresa A ───────┐
│ Nombre: [Empresa A - 50/50]          │
│                                  │
│ Empresa: [Empresa A]                 │
│                                  │
│ Líneas:                             │
│ • 50% al firmar contrato            │
│ • 50% a 30 días de inicio           │
│                                  │
│ Aplicación:                         │
│ ☑ Por defecto para nuevos contratos │
│ ☑ Visible para selection           │
│ ☑ Editable por usuarios            │
└─────────────────────────────────────────┘
```

#### Términos Consolidados

**Términos Globales:**
- Aplicables a todas las empresas
- Política corporativa estándar
- Facilita consolidación

### Cuentas Bancarias por Empresa

#### Configuración Individual

```
┌─ Cuentas Bancarias Multiempresa ─────┐
│ Empresa A:                            │
│ • Banco Pichincha - Cuenta Corriente │
│ • Banco Guayaquil - Cuenta Ahorros   │
│                                  │
│ Empresa B:                            │
│ • Banco Pacífico - Cuenta Corriente  │
│ • Banco Bolivariano - Cuenta Ahorros │
│                                  │
│ Empresa C:                            │
│ • Banco Solidario - Cuenta Corriente │
│                                  │
│ ☑ Mostrar según empresa del contrato│
│ ☑ Auto-selección según cliente      │
└─────────────────────────────────────────┘
```

## Reportes Multiempresa

### Configuración de Reportes

#### Reportes por Empresa

**Crear vistas específicas:**

```
┌─ Configuración de Reportes ───────────┐
│ Reporte: [Contratos por Empresa]      │
│                                  │
│ Filtros disponibles:                 │
│ • Empresa (dropdown)                │
│ • Fecha (rango)                     │
│ • Estado (múltiple)                 │
│ • Cliente (múltiple)                │
│ • Monto (rango)                     │
│                                  │
│ Agrupación:                          │
│ ☑ Por empresa                       │
│ ☑ Por estado                        │
│ ☑ Por mes                           │
│                                  │
│ Visualización:                       │
│ ☑ Tabla pivote                      │
│ ☑ Gráfico de barras                 │
│ ☑ Gráfico de líneas                 │
│ ☑ Exportar Excel                    │
└─────────────────────────────────────────┘
```

#### Reportes Consolidados

**Consolidación de Datos:**

```
┌─ Reporte Consolidado ─────────────────┐
│ Título: [Resumen Ejecutivo - Todas las Empresas] │
│                                  │
│ Métricas incluidas:                 │
│ • Total contratos por empresa      │
│ • Monto total por empresa          │
│ • Tasa de conversión por empresa   │
│ • Tiempo promedio por empresa      │
│ • Rentabilidad por empresa         │
│                                  │
│ Período:                            │
│ ☑ Mensual                          │
│ ☑ Trimestral                       │
│ ☑ Anual                            │
│                                  │
│ Formato:                            │
│ ☑ Dashboard ejecutivo              │
│ ☑ PDF detallado                    │
│ ☑ Excel para análisis             │
└─────────────────────────────────────────┘
```

### Dashboards Multiempresa

#### Dashboard Ejecutivo

**Métricas Globales:**

```
┌─ Dashboard Ejecutivo Multiempresa ───┐
│                                          │
│ RESUMEN GENERAL                         │
│ ┌─────────┬─────────┬─────────┬─────────┐ │
│ │Empresa A│Empresa B│Empresa C│  Total  │ │
│ ├─────────┼─────────┼─────────┼─────────┤ │
│ │ 24      │   18    │   12    │   54    │ │
│ │$48,500  │$36,200  │$24,100  │$108,800 │ │
│ └─────────┴─────────┴─────────┴─────────┘ │
│                                          │
│ TENDENCIAS MENSUALES                     │
│ [Gráfico de líneas con 3 series]        │
│                                          │
│ TOP 5 CLIENTES CONSOLIDADOS              │
│ 1. Cliente ABC - $15,200                 │
│ 2. Cliente XYZ - $12,800                 │
│ 3. Cliente DEF - $9,400                  │
│                                          │
│ ALERTAS                                  │
│ ⚠️ 3 contratos próximos a vencer       │
│ ⚠️ 2 facturas pendientes de pago       │
└──────────────────────────────────────────┘
```

#### Filtros de Dashboard

```
┌─ Filtros Dashboard ───────────────────┐
│ Empresa:                               │
│ ☑ Empresa A                            │
│ ☑ Empresa B                            │
│ ☑ Empresa C                            │
│ ☑ Todas (Seleccionar todas)           │
│                                  │
│ Período:                               │
│ ○ Último mes                          │
│ ○ Últimos 3 meses                     │
│ ○ Este año                            │
│ ○ Personalizado: [___] a [___]        │
│                                  │
│ Estado:                                │
│ ☑ Borrador                            │
│ ☑ Enviado                             │
│ ☑ Confirmado                          │
│ ☑ En Progreso                         │
│ ☑ Completado                          │
│                                  │
│ [Aplicar Filtros] [Limpiar] [Guardar] │
└─────────────────────────────────────────┘
```

## Workflow Multiempresa

### Aprobaciones por Empresa

#### Configurar Workflows

**Flujo de Aprobación Variable:**

```
┌─ Workflow Empresa A ──────────────────┐
│ Borrador → Manager → Director → Cliente│
│                                  │
│ Empresa B:                          │
│ Borrador → Director → Cliente       │
│                                  │
│ Empresa C:                          │
│ Borrador → Manager → Cliente        │
│                                  │
│ Matriz:                             │
│ Borrador → Manager → Director → CEO → Cliente │
│                                  │
│ Configuración por empresa           │
│ [Guardar Configuración]             │
└─────────────────────────────────────────┘
```

#### Configurar en Odoo

**Acceso:**
```
Configuración > Técnico > Flujos de Trabajo
```

**Configurar actividades:**
- Definir transiciones por empresa
- Asignar usuarios aprobadores
- Configurar condiciones
- Automatizar notificaciones

### Notificaciones Multiempresa

#### Configurar Alertas

**Alertas por Empresa:**

```
┌─ Configuración de Alertas ───────────┐
│ Empresa A:                            │
│ ☑ Contratos próximos a vencer        │
│ ☑ Facturas pendientes                 │
│ ☑ Servicios en retraso                │
│ ☑ Revisiones pendientes               │
│                                  │
│ Destinatarios:                       │
│ • Manager Empresa A                   │
│ • Supervisor Operaciones             │
│ • Administrador Sistema              │
│                                  │
│ Frecuencia:                          │
│ ☑ Tiempo real                        │
│ ☑ Resumen diario (9:00 AM)           │
│ ☑ Resumen semanal (Lunes 9:00 AM)    │
│                                  │
│ [Guardar] [Probar Alertas]          │
└─────────────────────────────────────────┘
```

#### Canales de Notificación

**Por Tipo de Alerta:**

- **Alertas Críticas**: Email + SMS + Popup
- **Alertas Importantes**: Email + Popup
- **Información**: Solo Popup
- **Resúmenes**: Email diario/semanal

## Consolidación de Datos

### Reportes Financieros

#### Balance Consolidado

```
┌─ Balance Consolidado ─────────────────┐
│                             
│ INGRESOS POR EMPRESA                   │
│ Empresa A: $48,500 (44%)               │
│ Empresa B: $36,200 (33%)               │
│ Empresa C: $24,100 (22%)               │
│ TOTAL: $108,800 (100%)                 │
│                             
│ CRECIMIENTO VS MES ANTERIOR            │
│ Empresa A: +15%                        │
│ Empresa B: +8%                         │
│ Empresa C: +22%                        │
│ Promedio: +15%                         │
│                             
│ INDICADORES CLAVE                       │
│ • Contratos activos: 54                │
│ • Tasa conversión: 78%                 │
│ • Tiempo promedio: 42 días             │
│ • Satisfacción: 4.2/5                  │
└─────────────────────────────────────────┘
```

#### Estado de Resultados Consolidado

```
┌─ Estado de Resultados Consolidado ───┐
│                            
│ INGRESOS                              │
│ Servicios de Asesoría: $75,600         │
│ Consultoría Especializada: $33,200     │
│ Total Ingresos: $108,800               │
│                            
│ COSTOS                                 │
│ Personal: $54,400 (50%)               │
│ Materiales: $10,880 (10%)             │
│ Operativos: $21,760 (20%)             │
│ Total Costos: $87,040 (80%)           │
│                            
│ UTILIDAD BRUTA: $21,760 (20%)         │
│                            
│ GASTOS ADMINISTRATIVOS                │
│ Administración: $8,760 (8%)           │
│ Ventas: $5,440 (5%)                   │
│ Total Gastos: $14,200 (13%)           │
│                            
│ UTILIDAD NETA: $7,560 (7%)            │
│                            
│ Margen por Empresa:                    │
│ • Empresa A: 8.5%                     │
│ • Empresa B: 6.2%                     │
│ • Empresa C: 5.8%                     │
│ • Promedio: 7.0%                      │
└─────────────────────────────────────────┘
```

### KPIs Multiempresa

#### Métricas Comparativas

```
┌─ KPIs Comparativos ───────────────────┐
│                          
│ PRODUCTIVIDAD                           
│ Contratos/Empleado/Mes:                
│ • Empresa A: 2.4                      │
│ • Empresa B: 1.8                      │
│ • Empresa C: 2.0                      │
│ • Promedio: 2.1                       │
│                            
│ RENTABILIDAD                            
│ Margen Bruto:                          
│ • Empresa A: 22%                       │
│ • Empresa B: 19%                       │
│ • Empresa C: 18%                       │
│ • Promedio: 20%                        │
│                            
│ CALIDAD                                 
│ Satisfacción Cliente (1-5):            
│ • Empresa A: 4.3                       │
│ • Empresa B: 4.1                       │
│ • Empresa C: 4.2                       │
│ • Promedio: 4.2                        │
│                            
│ TIEMPO DE ENTREGA                       
│ Días Promedio:                         
│ • Empresa A: 38                        │
│ • Empresa B: 45                        │
│ • Empresa C: 43                        │
│ • Promedio: 42                         │
└─────────────────────────────────────────┘
```

## Configuración de Usuarios Multiempresa

### Gestión de Usuarios

#### Asignación de Empresas

**Configurar por Usuario:**

```
┌─ Configuración Usuario ───────────────┐
│ Usuario: [Juan Pérez]                  │
│                                  │
│ Empresas Asignadas:                    │
│ ☑ Empresa A (Principal)              │
│ ☐ Empresa B                          │
│ ☐ Empresa C                          │
│ ☐ Empresa Matriz                      │
│                                  │
│ Empresa Activa: [Empresa A]            │
│                                  │
│ Roles en cada empresa:                 │
│ Empresa A:                             │
│ • Contratos Usuario                   │
│ • Contratos Manager                   │
│                                  │
│ [Guardar] [Asignar Múltiples]        │
└─────────────────────────────────────────┘
```

#### Permisos Granulares

**Configurar por Módulo:**

```
┌─ Permisos por Módulo ─────────────────┐
│ Usuario: [Juan Pérez]                  │
│                                  │
│ MÓDULO CONTRATOS                      │
│ Empresa A:                             │
│ ☑ Crear contratos                     │
│ ☑ Editar contratos                    │
│ ☑ Eliminar contratos                  │
│ ☑ Cambiar estados                     │
│ ☑ Generar reportes                    │
│                                  │
│ Empresa B:                             │
│ ☐ Crear contratos                     │
│ ☑ Ver contratos                       │
│ ☑ Generar reportes                    │
│                                  │
│ MÓDULO SERVICIOS                      │
│ ☑ Gestión completa                   │
│ ☑ Configuración                      │
│                                  │
│ [Guardar Configuración]               │
└─────────────────────────────────────────┘
```

### Configuración de Portal Multiempresa

#### Clientes Multiempresa

**Configurar acceso por empresa:**

```
┌─ Configuración Portal ────────────────┐
│ Cliente: [ABC Corporation]             │
│                                  │
│ Empresas Accesibles:                   │
│ ☑ Contratos Empresa A                 │
│ ☑ Contratos Empresa B                 │
│ ☑ Contratos Empresa C                 │
│                                  │
│ Permisos:                              │
│ ☑ Ver contratos propios              │
│ ☑ Descargar documentos               │
│ ☑ Recibir notificaciones             │
│ ☐ Aprobar contratos                   │
│                                  │
│ Contactos del Cliente:                 │
│ • Contacto Principal: Juan Pérez       │
│ • Contacto Facturación: María López    │
│ • Contacto Técnico: Carlos García      │
│                                  │
│ [Guardar] [Enviar Credenciales]      │
└─────────────────────────────────────────┘
```

#### Vista del Cliente

**Dashboard Cliente Multiempresa:**

```
┌─ Portal Cliente - ABC Corporation ────┐
│                                  
│ RESUMEN POR EMPRESA                    │
│ ┌─────────────┬─────────┬─────────┐   │
│ │Empresa A    │Empresa B│Empresa C│   │
│ │3 contratos  │2 contratos│1 contrato│  │
│ │$15,200      │$8,500   │$3,200  │   │
│ └─────────────┴─────────┴─────────┘   │
│                                  
│ CONTRATOS ACTIVOS                     │
│ CON-001 - Empresa A - $5,000 - En Progreso │
│ CON-003 - Empresa B - $4,500 - Confirmado │
│ CON-005 - Empresa A - $10,200 - Borrador │
│                                  
│ PRÓXIMOS VENCIMIENTOS                  │
│ • CON-001: 15 días                     │
│ • CON-003: 7 días                      │
│                                  
│ FACTURAS PENDIENTES                    │
│ • Factura #001 - $2,500 - Vence 10/Nov │
│ • Factura #002 - $1,800 - Vence 15/Nov │
└─────────────────────────────────────────┘
```

## Sincronización de Datos

### Configurar Sincronización

#### Entre Empresas

**Servicios Compartidos:**
- Actualización de catálogo
- Cambio de precios
- Nuevos productos
- Políticas corporativas

```
┌─ Configuración Sincronización ────────┐
│ Sincronizar:                           │
│ ☑ Catálogo de productos               │
│ ☐ Precios (requiere aprobación)       │
│ ☐ Políticas de calidad                │
│ ☑ Templates de documentos             │
│ ☑ Configuraciones técnicas            │
│                                  │
│ Frecuencia:                            │
│ ○ Manual                              │
● Automática (cada hora)                  │
│ ○ Diariamente (00:00)                 │
│                                  │
│ Conflictos:                            │
│ ○ Última modificación gana            │
● Aprobación requerida                  │
│ ○ Empresa matriz decide               │
│                                  │
│ [Guardar] [Sincronizar Ahora]        │
└─────────────────────────────────────────┘
```

### Backup y Seguridad Multiempresa

#### Estrategia de Backup

**Por Empresa:**

```
┌─ Estrategia de Backup ────────────────┐
│ Backup Completo (Semanal):            │
│ • Todas las empresas                  │
│ • Filestore completo                  │
│ • Base de datos completa              │
│                                  │
│ Backup Diferencial (Diario):          │
│ • Empresa A                           │
│ • Empresa B                           │
│ • Empresa C                           │
│                                  │
│ Retención:                            │
│ • Completo: 4 semanas                 │
│ • Diferencial: 30 días                │
│                                  │
│ Ubicación:                            │
│ • Servidor local                      │
│ • Cloud storage                       │
│ • Servidor remoto                     │
│                                  │
│ [Configurar] [Probar] [Restaurar]    │
└─────────────────────────────────────────┘
```

#### Permisos de Seguridad

**Por Nivel de Acceso:**

```
┌─ Niveles de Seguridad ─────────────────┐
│ NIVEL 1 - USUARIOS                     │
│ • Acceso solo a su empresa            │
│ • Datos filtrados automáticamente     │
│ • No acceso a configuración           │
│                                  │
│ NIVEL 2 - MANAGERS                    │
│ • Acceso a su empresa                 │
│ • Configuración de empresa            │
│ • Reportes de su empresa              │
│                                  │
│ NIVEL 3 - DIRECTORES                  │
│ • Acceso a múltiples empresas         │
│ • Reportes consolidados               │
│ • Configuración avanzada              │
│                                  │
│ NIVEL 4 - ADMINISTRADORES             │
│ • Acceso completo                     │
│ • Configuración global                │
│ • Auditoría y logs                   │
│ • Gestión de usuarios                 │
└─────────────────────────────────────────┘
```

## Migración y Actualizaciones

### Migración de Datos

#### Por Empresa

**Proceso de Migración:**

```
┌─ Migración por Empresa ───────────────┐
│ Fase 1: Preparación                    │
│ • Backup de datos actuales            │
│ • Validación de integridad            │
│ • Identificación de dependencias      │
│                                  │
│ Fase 2: Exportación                    │
│ • Exportar contratos por empresa      │
│ • Exportar servicios                  │
│ • Exportar anexos                     │
│ • Exportar configuraciones            │
│                                  │
│ Fase 3: Transformación                 │
│ • Mapear campos por empresa           │
│ • Ajustar secuencias                  │
│ • Actualizar referencias              │
│                                  │
│ Fase 4: Importación                    │
│ • Importar datos por empresa          │
│ • Validar integridad                  │
│ • Configurar permisos                 │
│                                  │
│ Fase 5: Validación                     │
│ • Pruebas por empresa                 │
│ • Verificación de accesos             │
│ • Reportes de validación              │
│                                  │
│ [Iniciar Migración] [Cancelar]        │
└─────────────────────────────────────────┘
```

### Actualizaciones Multiempresa

#### Plan de Actualización

**Coordinación entre Empresas:**

```
┌─ Plan de Actualización ───────────────┐
│ Preparación (Semana -2):               │
│ • Comunicar actualización              │
│ • Backup completo                      │
│ • Pruebas en ambiente de desarrollo   │
│ • Documentar cambios                   │
│                                  │
│ Actualización (Día 0):                 │
│ • Ventana de mantenimiento: 2-6 AM    │
│ • Actualización servidor              │
│ • Actualización módulos               │
│ • Migración de base de datos          │
│                                  │
│ Validación (Día 0):                    │
│ • Pruebas por empresa                 │
│ • Verificación de accesos             │
│ • Confirmación de funcionamiento      │
│                                  │
│ Monitoreo (Semana +1):                 │
│ • Seguimiento diario                  │
│ • Resolución de problemas             │
│ • Feedback de usuarios                │
│                                  │
│ [Iniciar Actualización] [Programar]    │
└─────────────────────────────────────────┘
```

## Mejores Prácticas Multiempresa

### Gestión de Datos

#### Separación de Datos

**Principios:**
- Datos financieros completamente separados
- Configuraciones específicas por empresa
- Reportes consolidados solo para directivos
- Auditoría independiente por empresa

**Implementación:**
- Reglas de acceso estrictas
- Secuencias independientes
- Cuentas contables separadas
- Reportes por empresa primero

### Coordinación de Procesos

#### Estándares Globales

**Políticas Corporativas:**
- Plantillas de contrato estándar
- Términos de pago corporativos
- Procesos de aprobación
- Métricas de calidad

**Flexibilidad Local:**
- Precios específicos por mercado
- Servicios especializados
- Ajustes regulatorios locales
- Preferencias de cliente

### Optimización de Rendimiento

#### Recursos Compartidos

**Servicios Centralizados:**
- Catálogo de productos base
- Templates de documentos
- Configuraciones técnicas
- Políticas de calidad

**Optimización por Empresa:**
- Índices específicos
- Caches por empresa
- Reportes optimizados
- Backup incremental

---

**Fecha de última actualización**: 26 de octubre de 2025
**Versión del manual**: 1.0.0