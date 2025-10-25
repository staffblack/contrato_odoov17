# Manual de Usuario - Módulo de Contratos para Odoo v17

## Índice

1. [Introducción](#introducción)
2. [Navegación del Módulo](#navegación-del-módulo)
3. [Gestión de Contratos](#gestión-de-contratos)
4. [Gestión de Servicios](#gestión-de-servicios)
5. [Gestión de Anexos](#gestión-de-anexos)
6. [Flujo de Estados](#flujo-de-estados)
7. [Reportes y Análisis](#reportes-y-análisis)
8. [Configuración de Usuario](#configuración-de-usuario)
9. [Mejores Prácticas](#mejores-prácticas)

## Introducción

El módulo de Gestión de Contratos de Servicios Profesionales proporciona una solución completa para gestionar contratos desde su creación hasta su finalización. Este manual está diseñado para usuarios finales que interactúan diariamente con el sistema.

### Funcionalidades Principales

- ✅ Creación y gestión completa de contratos
- ✅ Vinculación con órdenes de venta
- ✅ Gestión detallada de servicios
- ✅ Control de anexos y documentos
- ✅ Cálculos automáticos de montos
- ✅ Seguimiento de estados y vencimientos
- ✅ Portal de cliente integrado
- ✅ Reportes y análisis avanzados

## Navegación del Módulo

### Menú Principal

Una vez instalado el módulo, you'll see el menú **Contratos V2** en la barra de aplicaciones de Odoo:

```
Contratos V2
├── Todos los Contratos
├── Nuevo Contrato
├── Servicios
├── Anexos
└── Reportes
    ├── Análisis de Contratos
    ├── Contratos por Estado
    └── Contratos por Cliente
```

### Iconos y Estados

**Iconos de Estados de Contrato:**
- 🔵 **Borrador**: Contrato en creación
- 🟡 **Enviado**: Enviado al cliente
- 🟠 **Confirmado**: Confirmado por cliente
- 🟢 **En Progreso**: Servicios en ejecución
- ✅ **Completado**: Contrato finalizado
- ❌ **Cancelado**: Contrato cancelado
- ⏰ **Expirado**: Contrato vencido

## Gestión de Contratos

### Crear un Nuevo Contrato

#### Paso 1: Acceso
1. Ir a **Contratos V2 > Nuevo Contrato**
2. Se abre el formulario de creación de contrato

#### Paso 2: Información Básica

**Campos Obligatorios:**
- **Nombre del Contrato**: Descripción clara del servicio
- **Cliente**: Seleccionar del catálogo o crear nuevo
- **Fecha de Inicio**: Fecha de inicio de servicios
- **Fecha de Fin**: Fecha de finalización
- **Empresa**: Empresa que presta el servicio

**Campos Opcionales:**
- **Descripción**: Descripción general del contrato
- **Número de Contrato**: Se genera automáticamente
- **Referencia Externa**: Referencia externa opcional

#### Paso 3: Configuración de Servicios

1. **Acceder a la pestaña "Servicios"**
2. **Agregar Servicios**:
   - Hacer clic en "Agregar línea"
   - Seleccionar producto/servicio
   - Ingresar cantidad
   - Configurar precio
   - Definir fechas de entrega

**Campos de Servicios:**
- **Producto/Servicio**: Del catálogo de productos
- **Cantidad**: Número de unidades
- **Precio Unitario**: Precio por unidad
- **Impuesto**: Impuesto aplicable
- **Fecha de Entrega**: Fecha límite
- **Horas Estimadas**: Tiempo estimado
- **Descripción**: Detalles específicos

#### Paso 4: Términos de Pago

**Acceder a la pestaña "Pagos y Bancos"**

**Configurar:**
1. **Término de Pago**:
   - Seleccionar de lista predefinida
   - "50% al firmar, 50% al entregar"
   - "Pago completo al contratar"
   - Crear término personalizado

2. **Cuentas Bancarias**:
   - Seleccionar cuenta para transferencias
   - Mostrar datos bancarios al cliente

#### Paso 5: Obligaciones y Términos

**Acceder a la pestaña "Obligaciones"**

**Definir:**
- **Obligaciones del Cliente**: Qué debe hacer el cliente
- **Obligaciones del Proveedor**: Compromisos del proveedor
- **Limitaciones**: Restricciones y limitaciones
- **Condiciones Especiales**: Términos específicos

#### Paso 6: Anexos (Opcional)

**Acceder a la pestaña "Anexos"**

**Gestionar:**
- **Crear Anexo**: Agregar documento anexo
- **Subir Archivos**: Adjuntar archivos
- **URLs Externas**: Enlaces a documentos online
- **Aprobaciones**: Solicitar aprobación

### Formulario de Contrato Completo

#### Pestaña "Información General"
```
┌─ Información General ─────────────────────────┐
│ Nombre del Contrato: [________________]      │
│ Cliente: [____________] (🔗)                 │
│ Empresa: [__________] (🔗)                   │
│ Fecha de Firma: [__/__/____]                 │
│ Fecha de Inicio: [__/__/____]                │
│ Fecha de Fin: [__/__/____]                   │
│ Duración: [___] días                         │
│ Estado: [Enviado]                            │
└──────────────────────────────────────────────┘
```

#### Pestaña "Servicios"
```
┌─ Servicios ──────────────────────────────────┐
│ [+ Agregar Servicio]                         │
│ ┌─────────────────────────────────────────┐ │
│ │ Servicio | Cant. | Precio | Total       │ │
│ │ [Producto] | [1] | [1000] | [1000]     │ │
│ │ [Servicio] | [2] | [500] | [1000]      │ │
│ │                           SUBTOTAL: 2000│ │
│ │                           IVA (12%): 240│ │
│ │                           TOTAL: 2240   │ │
│ └─────────────────────────────────────────┘ │
└──────────────────────────────────────────────┘
```

#### Pestaña "Pagos y Bancos"
```
┌─ Pagos y Bancos ─────────────────────────────┐
│ Término de Pago: [50% firmar, 50% entregar] │
│ ┌─ Detalles del Término ─────────────────┐ │
│ │ • 50% al firmar contrato               │ │
│ │ • 50% a 30 días de inicio              │ │
│ └────────────────────────────────────────┘ │
│ Cuentas Bancarias:                          │
│ • Banco Pichincha                          │
│ • Cuenta Corriente: 220010112345678901     │
└──────────────────────────────────────────────┘
```

### Acciones de Contrato

#### Cambiar Estado

**Botones de Acción Disponibles:**

1. **Enviar Contrato** (Borrador → Enviado)
   - Cambia estado a "Enviado"
   - Envía notificación al cliente
   - Bloquea edición de campos básicos

2. **Confirmar Contrato** (Enviado → Confirmado)
   - Confirma por parte del cliente
   - Calcula fechas de pago
   - Prepara inicio de servicios

3. **Iniciar Servicios** (Confirmado → En Progreso)
   - Marca inicio de ejecución
   - Crea actividades de seguimiento
   - Habilita facturación

4. **Completar Contrato** (En Progreso → Completado)
   - Finaliza contrato
   - Calcula totales finales
   - Genera reporte final

5. **Cancelar Contrato** (Cualquier estado → Cancelado)
   - Cancela contrato por motivos específicos
   - Mantiene historial de auditoría
   - Bloquea modificaciones

#### Acciones Adicionales

**Botón "Acciones":**
- **Generar PDF**: Crea documento PDF
- **Generar Word**: Crea documento Word
- **Enviar por Email**: Envía por correo electrónico
- **Imprimir**: Imprime contrato
- **Duplicar**: Crea copia del contrato
- **Renovar**: Crea nuevo contrato basado en existente

**Botones de Navegación:**
- **Ver Orden de Sale**: Ver orden de venta relacionada
- **Ver Facturas**: Ver facturas generadas
- **Ver Pagos**: Ver pagos recibidos
- **Ver Actividades**: Ver seguimiento de actividades

### Vista Lista de Contratos

#### Acceso
**Contratos V2 > Todos los Contratos**

#### Filtros Disponibles

**Filtros Rápidos:**
- Todos
- Borradores
- Enviados
- Confirmados
- En Progreso
- Completados
- Expirados
- Cancelados

**Filtros Avanzados:**
```
┌─ Filtros Avanzados ─────────────────────────┐
│ Cliente: [_________]                        │
│ Empresa: [_________]                        │
│ Estado: [Enviado]                           │
│ Fecha Inicio: [__/__/____] a [__/__/____]  │
│ Monto: Desde [____] Hasta [____]           │
│ Vencimiento: Próximos 30 días               │
└──────────────────────────────────────────────┘
```

#### Vista Kanban

**Organización por Estados:**

```
Borrador (3)     Enviado (5)     Confirmado (2)    En Progreso (4)
┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│ CON-001     │ │ CON-003     │ │ CON-002     │ │ CON-004     │
│ Cliente ABC │ │ Cliente XYZ │ │ Cliente DEF │ │ Cliente GHI │
│ $2,240      │ │ $1,500      │ │ $3,200      │ │ $1,800      │
└─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
```

#### Campos en Vista Lista

**Columnas Visibles:**
- **Número**: Número único del contrato
- **Nombre**: Nombre descriptivo
- **Cliente**: Cliente contratante
- **Fecha Inicio**: Inicio de servicios
- **Fecha Fin**: Fin de servicios
- **Total**: Monto total del contrato
- **Estado**: Estado actual
- **Usuario**: Responsable del contrato
- **Empresa**: Empresa que presta servicio

## Gestión de Servicios

### Acceso a Servicios

**Navegación:**
- **Contratos V2 > Servicios**
- Desde un contrato específico, pestaña "Servicios"

### Crear Servicio

#### Paso 1: Información Básica

**Campos Obligatorios:**
- **Contrato**: Contrato al que pertenece
- **Producto/Servicio**: Del catálogo de productos
- **Cantidad**: Número de unidades
- **Precio Unitario**: Precio por unidad

**Campos Opcionales:**
- **Categoría**: Clasificación del servicio
- **Tipo de Servicio**: Asesoría, capacitación, consultoría
- **Modalidad**: Presencial, virtual, híbrida

#### Paso 2: Detalles de Ejecución

**Fechas y Plazos:**
- **Fecha de Entrega**: Fecha límite
- **Días de Duración**: Duración estimada
- **Horas Estimadas**: Tiempo de trabajo
- **Fechas de Revisión**: Fechas para revisiones

**Especificaciones:**
- **Descripción Detallada**: Especificaciones técnicas
- **Inclusiones**: Qué incluye el servicio
- **Exclusiones**: Qué no incluye
- **Limitaciones**: Restricciones aplicables

#### Paso 3: Revisiones y Entregables

**Control de Calidad:**
- **Número de Revisiones**: Cantidad incluida
- **Días para Revisión**: Tiempo permitido
- **Entregables**: Documentos a entregar
- **Criterios de Aceptación**: Requisitos de calidad

### Formulario de Servicio

```
┌─ Información del Servicio ─────────────────┐
│ Contrato: [CON-001 - Cliente ABC]         │
│ Producto: [Asesoría Académica] (🔗)        │
│ Categoría: [Consultoría]                   │
│ Tipo: [Asesoría]                           │
│ Modalidad: [Virtual]                       │
└────────────────────────────────────────────┘

┌─ Cantidades y Precios ────────────────────┐
│ Cantidad: [1]                             │
│ Unidad: [Unidad]                          │
│ Precio Unitario: [1000.00]                │
│ Subtotal: [1000.00]                       │
│ Impuesto: [12%]                           │
│ Total: [1120.00]                          │
└────────────────────────────────────────────┘

┌─ Fechas y Plazos ─────────────────────────┐
│ Fecha Entrega: [15/12/2025]               │
│ Días Duración: [30]                       │
│ Horas Estimadas: [20]                     │
│ Fecha Revisión: [20/12/2025]              │
└────────────────────────────────────────────┘

┌─ Especificaciones ────────────────────────┐
│ Descripción:                              │
│ [____________________________]           │
│                                           │
│ Incluye:                                  │
│ • [Asesoría personalizada]                │
│ • [Documentos de apoyo]                   │
│                                           │
│ No Incluye:                               │
│ • [Implementación]                        │
│ • [Capacitación adicional]                │
└────────────────────────────────────────────┘
```

### Servicios Múltiples en un Contrato

**Ejemplo de Contrato con Múltiples Servicios:**

```
┌─ Servicios del Contrato CON-001 ──────────┐
│ 1. Asesoría Académica                     │
│    • Cantidad: 1, Precio: $1,000         │
│    • Entrega: 15/12/2025                 │
│                                           │
│ 2. Capacitación Presencial                │
│    • Cantidad: 2 días, Precio: $500/día  │
│    • Entrega: 20/12/2025                 │
│                                           │
│ 3. Documentación Técnica                  │
│    • Cantidad: 1, Precio: $300          │
│    • Entrega: 25/12/2025                 │
│                                           │
│ TOTAL SERVICIOS: $2,300                   │
│ IMPUESTOS (12%): $276                     │
│ TOTAL CONTRATO: $2,576                    │
└────────────────────────────────────────────┘
```

## Gestión de Anexos

### Concepto de Anexos

Los anexos son documentos complementarios al contrato principal que pueden incluir:
- Especificaciones técnicas
- Términos y condiciones adicionales
- Documentos legales
- Planos y diagramas
- Referencias y bibliografía
- Cronogramas detallados

### Crear Anexo

#### Paso 1: Información Básica

**Campos Obligatorios:**
- **Contrato**: Contrato padre
- **Nombre del Anexo**: Título descriptivo
- **Tipo de Anexo**: Seleccionar categoría

**Tipos de Anexo Disponibles:**
- Especificación Técnica
- Cronograma
- Términos Adicionales
- Documento Legal
- Plan/Diagrama
- Referencias
- Otros

#### Paso 2: Contenido del Anexo

**Opciones de Contenido:**

1. **Archivo Adjunto**:
   - Subir archivo desde computadora
   - Formatos soportados: PDF, DOC, DOCX, XLS, XLSX, JPG, PNG

2. **URL Externa**:
   - Enlace a documento online
   - Google Drive, Dropbox, SharePoint

3. **Contenido de Texto**:
   - Editor HTML integrado
   - Formato enriquecido

#### Paso 3: Control de Aprobación

**Configurar Aprobación:**
- **Anexo Requerido**: Marcar si es obligatorio
- **Aprobado**: Estado de aprobación
- **Aprobado Por**: Usuario que aprueba
- **Fecha Aprobación**: Fecha de aprobación
- **Notas de Aprobación**: Comentarios adicionales

**Niveles de Confidencialidad:**
- Público
- Interno
- Confidencial
- Restringido

### Flujo de Anexos

#### Estados de Anexos

1. **Borrador** (Draft)
   - Creación inicial
   - Edición permitida
   - Sin aprobación requerida

2. **En Revisión** (Review)
   - Enviado para revisión
   - Edición limitada
   - Aprobación pendiente

3. **Aprobado** (Approved)
   - Aprobado por responsable
   - Solo lectura
   - Integrado al contrato

4. **Rechazado** (Rejected)
   - Rechazado por responsable
   - Requiere corrección
   - Vuelve a estado "En Revisión"

5. **Cancelado** (Cancelled)
   - Cancelado por algún motivo
   - No aplica al contrato
   - Mantiene historial

#### Proceso de Aprobación

```
Creación → En Revisión → Aprobación → Aprobado
               ↓
          Rechazo → Corrección → Nueva Revisión
```

### Formulario de Anexo

```
┌─ Información del Anexo ───────────────────┐
│ Contrato: [CON-001 - Cliente ABC]         │
│ Nombre: [Especificaciones Técnicas]       │
│ Tipo: [Especificación Técnica]            │
│ Categoría: [Tecnología]                   │
│ Versión: [1.0]                            │
│ Estado: [En Revisión]                     │
└────────────────────────────────────────────┘

┌─ Contenido ───────────────────────────────┐
│ Archivo: [Especificaciones.pdf] (Subir)   │
│ URL: [https://drive.google.com/...]       │
│                                          │
│ ┌─ Vista Previa del Contenido ─────────┐ │
│ │ [Vista previa en HTML]               │ │
│ └──────────────────────────────────────┘ │
└────────────────────────────────────────────┘

┌─ Control de Aprobación ──────────────────┐
│ ☑ Anexo Requerido                        │
│ Estado: [En Revisión]                     │
│ Responsable: [Juan Pérez]                 │
│ Aprobado Por: [______]                    │
│ Fecha Aprobación: [________]              │
│                                          │
│ Notas de Aprobación:                     │
│ [____________________________]           │
│                                          │
│ [Enviar a Revisión] [Aprobar] [Rechazar] │
└────────────────────────────────────────────┘
```

### Gestión de Versiones

**Control Automático:**
- Cada modificación crea una nueva versión
- Historial de cambios completo
- Posibilidad de revertir a versión anterior

**Información de Versión:**
```
┌─ Historial de Versiones ─────────────────┐
│ Versión 2.1 - 26/10/2025 - Juan Pérez    │
│ • Actualización especificaciones técnicas│
│                                           │
│ Versión 2.0 - 25/10/2025 - María García  │
│ • Adición cronograma detallado          │
│                                           │
│ Versión 1.0 - 24/10/2025 - Juan Pérez    │
│ • Versión inicial                       │
└────────────────────────────────────────────┘
```

## Flujo de Estados

### Estados del Contrato

#### 1. Borrador (Draft)

**Descripción:**
Contrato en creación, editable por el usuario creador.

**Características:**
- ✅ Completamente editable
- ✅ Puede ser eliminado
- ✅ Sin restricciones de campos
- ✅ No genera obligaciones

**Acciones Permitidas:**
- Editar todos los campos
- Agregar/modificar servicios
- Agregar/modificar anexos
- Eliminar contrato
- Enviar contrato

**Transiciones:**
- Borrador → Enviado (Enviar Contrato)
- Borrador → Cancelado (Cancelar Contrato)

#### 2. Enviado (Sent)

**Descripción:**
Contrato enviado al cliente para revisión y aprobación.

**Características:**
- ❌ Campos básicos bloqueados
- ✅ Puede agregar comentarios
- ✅ Puede solicitar modificaciones
- ✅ Genera notificación al cliente

**Acciones Permitidas:**
- Ver detalles completos
- Agregar comentarios
- Solicitar cambios
- Confirmar contrato
- Cancelar contrato

**Transiciones:**
- Enviado → Confirmado (Confirmar Contrato)
- Enviado → Cancelado (Cancelar Contrato)

#### 3. Confirmado (Confirmed)

**Descripción:**
Contrato confirmado por el cliente, listo para iniciar servicios.

**Características:**
- ❌ Edición restringida
- ✅ Contrato es vinculante
- ✅ Se calculan fechas de pago
- ✅ Se programa inicio de servicios

**Acciones Permitidas:**
- Ver contrato
- Iniciar servicios
- Ver términos de pago
- Ver facturas proyectadas

**Transiciones:**
- Confirmado → En Progreso (Iniciar Servicios)
- Confirmado → Cancelado (Cancelar Contrato)

#### 4. En Progreso (In Progress)

**Descripción:**
Servicios en ejecución según cronograma establecido.

**Características:**
- 📊 Seguimiento de avance
- 📅 Control de fechas
- 💰 Posibilidad de facturación parcial
- 🔄 Actualizaciones de estado

**Acciones Permitidas:**
- Actualizar progreso
- Generar facturas parciales
- Registrar entregas
- Solicitar aprobación
- Completar contrato

**Transiciones:**
- En Progreso → Completado (Completar Contrato)
- En Progreso → Cancelado (Cancelar Contrato)

#### 5. Completado (Completed)

**Descripción:**
Contrato finalizado, servicios entregados según especificaciones.

**Características:**
- 📋 Servicios completados
- ✅ Facturación finalizada
- 📄 Documentación archivada
- 🏆 Contrato exitoso

**Acciones Permitidas:**
- Ver reporte final
- Generar documentos finales
- Archivar contrato
- Renovar contrato

**Transiciones:**
- Completado → Renovar (Renovar Contrato)

#### 6. Cancelado (Cancelled)

**Descripción:**
Contrato cancelado por alguna razón específica.

**Características:**
- ❌ Contrato terminado
- 📝 Requiere motivo de cancelación
- 💼 Facturación según avance
- 📊 Reportes de cancelación

**Motivos de Cancelación:**
- Cliente solicitó cancelación
- Imposibilidad de cumplir términos
- Acuerdo mutuo
- Fuerza mayor

**Acciones Permitidas:**
- Ver motivo de cancelación
- Revisar facturación
- Generar reportes
- Archivar contrato

#### 7. Expirado (Expired)

**Descripción:**
Contrato vencido automáticamente por fecha límite.

**Características:**
- ⏰ Fecha de finalización superada
- 📧 Notificación automática
- 🔄 Requiere renovación
- 📊 Control automático

**Transiciones:**
- Expirado → Renovar (Renovar Contrato)

### Diagrama de Flujo de Estados

```
┌─────────────┐
│  Borrador   │
└──────┬──────┘
       │ Enviar
       ▼
┌─────────────┐     ┌─────────────┐
│   Enviado   │────▶│  Confirmado │
└──────┬──────┘     └──────┬──────┘
       │ Cancelar           │ Iniciar
       ▼                    ▼
┌─────────────┐     ┌─────────────┐
│  Cancelado  │     │En Progreso  │
└─────────────┘     └──────┬──────┘
                           │ Completar
                           ▼
                    ┌─────────────┐
                    │ Completado  │
                    └─────────────┘
                           │
                           ▼ (Renovar)
                       ┌─────────────┐
                       │   Nuevo     │
                       │ Contrato    │
                       └─────────────┘

       ┌─────────────────────────────┐
       │ Verificación Automática    │
       ▼                             ▼
┌─────────────┐              ┌─────────────┐
│ Cualquier   │              │  Expirado   │
│ Estado      │              └─────────────┘
└─────────────┘
```

### Transiciones Automáticas

#### Por Fecha

**Verificación Automática (Cron Job):**
- Ejecución: Diaria a las 00:00
- Función: `_cron_check_expired_contracts()`
- Acción: Marcar como expirados los contratos vencidos

**Cálculo Automático:**
```
Días para vencimiento = Fecha fin - Fecha actual
Si Días para vencimiento < 0:
    Estado = "Expirado"
```

#### Por Acciones de Usuario

**Reglas de Transición:**
1. **Enviar Contrato**:
   - Estado: Borrador → Enviado
   - Condición: Validar campos obligatorios
   - Acción: Enviar email al cliente

2. **Confirmar Contrato**:
   - Estado: Enviado → Confirmado
   - Condición: Aprobación del cliente
   - Acción: Calcular fechas de pago

3. **Iniciar Servicios**:
   - Estado: Confirmado → En Progreso
   - Condición: Fecha de inicio alcanzada
   - Acción: Crear actividades de seguimiento

4. **Completar Contrato**:
   - Estado: En Progreso → Completado
   - Condición: Todos los servicios completados
   - Acción: Generar factura final

### Notificaciones por Estado

#### Enviado
- **Para Cliente**: Email con contrato para revisión
- **Para Usuario**: Confirmación de envío

#### Confirmado
- **Para Cliente**: Confirmación de aprobación
- **Para Usuario**: Notificación de inicio de servicios
- **Para Contabilidad**: Preparación de facturación

#### En Progreso
- **Para Cliente**: Notificación de inicio
- **Para Usuario**: Recordatorios de seguimiento
- **Para Responsable**: Actividades asignadas

#### Completado
- **Para Cliente**: Entrega final y documentos
- **Para Usuario**: Informe de finalización
- **Para Gerencia**: Reporte de cumplimiento

#### Expirado
- **Para Cliente**: Notificación de vencimiento
- **Para Usuario**: Solicitud de renovación
- **Para Gerencia**: Lista de contratos vencidos

## Reportes y Análisis

### Acceso a Reportes

**Navegación:**
```
Contratos V2 > Reportes
├── Análisis de Contratos
├── Contratos por Estado
├── Contratos por Cliente
├── Contratos Expirados
├── Análisis de Servicios
└── Reportes Personalizados
```

### Análisis de Contratos

#### Vista Pivot

**Acceso:**
**Contratos V2 > Reportes > Análisis de Contratos**

**Dimensiones Disponibles:**
- Estado del contrato
- Cliente
- Empresa
- Mes de inicio
- Categoría de servicio

**Medidas Disponibles:**
- Cantidad de contratos
- Monto total
- Monto promedio
- Duración promedio

#### Vista de Gráfico

**Tipos de Gráfico:**
- **Barras**: Contratos por estado
- **Líneas**: Tendencia mensual
- **Pie**: Distribución por cliente
- **Área**: Acumulado de contratos

**Filtros Avanzados:**
```
┌─ Filtros ─────────────────────────────────┐
│ Fecha Inicio: [01/01/2025] a [31/12/2025] │
│ Cliente: [Todos]                           │
│ Estado: [Completado]                       │
│ Empresa: [Empresa Principal]               │
│ Monto: > $1,000                            │
└────────────────────────────────────────────┘
```

### Reportes por Estado

#### Contratos Completados

**Información Incluida:**
- Número y nombre del contrato
- Cliente contratante
- Fecha de inicio y fin
- Monto total
- Duración real vs. estimada
- Servicios completados

#### Contratos En Progreso

**Información Incluida:**
- Contratos activos
- Progreso actual
- Próximas entregas
- Facturación pendiente
- Fecha estimada de finalización

#### Contratos Expirados

**Información Incluida:**
- Contratos vencidos
- Días de retraso
- Acciones requeridas
- Facturación pendiente
- Seguimiento requerido

### Análisis de Servicios

#### Servicios por Categoría

**Gráfico de Distribución:**
- Servicios de asesoría
- Servicios de capacitación
- Consultoría técnica
- Otros servicios

#### Eficiencia de Servicios

**Métricas:**
- Tiempo promedio de entrega
- Satisfacción del cliente
- Recurrencia de servicios
- Rentabilidad por servicio

### Reportes Personalizados

#### Crear Reporte Personalizado

**Paso 1: Definir Estructura**
```
┌─ Configuración de Reporte ───────────────┐
│ Nombre: [Contratos Q4 2025]              │
│ Descripción: [Análisis trimestral]        │
│ │                                          │
│ Filtros:                                  │
│ • Fecha inicio: Q4 2025                  │
│ • Estado: Completado                     │
│ • Empresa: Principal                      │
│                                          │
│ Campos a incluir:                        │
│ ☑ Número de contrato                     │
│ ☑ Cliente                                 │
│ ☑ Fecha inicio                           │
│ ☑ Monto total                            │
│ ☑ Servicios                               │
│                                          │
│ Formato de salida:                        │
│ ○ PDF  ○ Excel  ○ CSV                     │
│                                          │
│ [Guardar] [Generar] [Programar]          │
└────────────────────────────────────────────┘
```

#### Programar Reportes

**Configuración Automática:**
- **Frecuencia**: Diaria, semanal, mensual
- **Destinatarios**: Email automático
- **Formato**: PDF, Excel
- **Condiciones**: Filtrado automático

### Métricas Clave de Rendimiento (KPI)

#### Métricas de Volumen

**Contratos por Mes:**
```
Ene: 12 contratos  $25,400
Feb: 15 contratos  $31,200
Mar: 18 contratos  $38,500
```

**Contratos por Estado:**
```
En Progreso: 24 contratos
Completados: 45 contratos
Pendientes: 8 contratos
Cancelados: 3 contratos
```

#### Métricas Financieras

**Monto Promedio por Contrato:**
- Promedio: $2,150
- Mediana: $1,800
- Máximo: $15,000
- Mínimo: $500

**Tiempo Promedio de Finalización:**
- Promedio: 45 días
- Mediana: 30 días
- Mínimo: 7 días
- Máximo: 180 días

#### Métricas de Calidad

**Tasa de Cumplimiento:**
```
Contratos completados a tiempo: 85%
Contratos con retraso: 12%
Contratos cancelados: 3%
```

**Satisfacción del Cliente:**
```
Excelente (5): 60%
Bueno (4): 25%
Regular (3): 12%
Malo (1-2): 3%
```

### Exportar Datos

#### Formatos Disponibles

**Excel (.xlsx):**
- Múltiples hojas
- Formato nativo
- Gráficos incluidos

**CSV (.csv):**
- Comma separated values
- Compatible con Excel
- Fácil importación

**PDF (.pdf):**
- Formato de reporte
- Gráficos rasterizados
- No editable

#### Opciones de Exportación

```
┌─ Opciones de Exportación ────────────────┐
│ ☑ Incluir gráficos                       │
│ ☑ Incluir filtros aplicados             │
│ ☑ Incluir fecha de generación           │
│ ☑ Incluir totales                       │
│                                          │
│ Nombre del archivo:                      │
│ [Reporte_Contratos_2025-10-26.xlsx]     │
│                                          │
│ [Exportar] [Cancelar]                    │
└────────────────────────────────────────────┘
```

## Configuración de Usuario

### Preferencias Personales

#### Configuración de Pantalla

**Acceso:**
**Configuración > Preferencias > Configuración Personal**

**Opciones:**
- **Vista por defecto**: Lista, Kanban, Formulario
- **Registros por página**: 20, 50, 100, 200
- **Mostrar notificaciones**: Email, Popup, Ambos
- **Zona horaria**: Personalizar zona horaria
- **Idioma**: Idioma de interfaz

#### Notificaciones

**Tipos de Notificación:**
- **Email**: Envío por correo electrónico
- **Popup**: Notificación en pantalla
- **Actividades**: Tareas en calendario

**Configuración por Evento:**
```
┌─ Notificaciones ─────────────────────────┐
│ Contratos nuevos: ☑ Email ☑ Popup       │
│ Estados cambiantes: ☑ Email ☑ Popup     │
│ Anexos en revisión: ☑ Email             │
│ Contratos vencidos: ☑ Email ☑ Popup     │
│ Facturas pendientes: ☑ Email             │
│                                          │
│ Email de resumen diario: ☑              │
│ Hora de envío: [09:00]                   │
└────────────────────────────────────────────┘
```

### Permisos y Accesos

#### Grupos de Usuario

**Contratos Usuario:**
- Crear y editar contratos propios
- Ver contratos asignados
- Generar documentos básicos
- No puede cancelar contratos

**Contratos Manager:**
- Acceso completo a todos los contratos
- Puede cambiar estados
- Puede cancelar contratos
- Puede configurar parámetros
- Acceso a todos los reportes

**Contratos Cliente:**
- Solo lectura desde portal
- Ver contratos propios
- Descargar documentos
- No puede modificar

#### Reglas de Acceso

**Por Estado:**
```
Borrador: Solo creador y manager
Enviado: Creador, cliente y manager
Confirmado: Equipo del contrato y manager
En Progreso: Equipo del contrato
Completado: Todos los roles con lectura
Cancelado: Solo manager
```

**Por Empresa:**
- Usuario ve solo contratos de su empresa
- Manager multi-empresa ve todos
- Configuración en Grupos de Seguridad

### Dashboard Personal

#### Widgets Disponibles

**Mis Contratos:**
- Contratos asignados al usuario
- Estados actuales
- Próximas fechas importantes

**Actividades Pendientes:**
- Tareas asignadas
- Revisiones pendientes
- Vencimientos próximos

**Métricas Personales:**
- Contratos completados este mes
- Tiempo promedio de finalización
- Satisfacción promedio del cliente

#### Configurar Dashboard

```
┌─ Personalizar Dashboard ─────────────────┐
│ Widgets disponibles:                     │
│ □ Mis Contratos (Arrastrar aquí)        │
│ □ Actividades Pendientes                │
│ □ Métricas Personales                   │
│ □ Contratos por Estado                  │
│ □ Calendario de Vencimientos            │
│                                          │
│ Tamaño de widgets:                       │
│ ○ Pequeño ○ Mediano ○ Grande           │
│                                          │
│ Actualización automática: cada 5 min     │
│                                          │
│ [Guardar Configuración] [Restaurar]      │
└────────────────────────────────────────────┘
```

## Mejores Prácticas

### Creación de Contratos

#### Estructura Recomendada

1. **Información Clara**:
   - Usar nombres descriptivos
   - Descripción detallada del servicio
   - Objetivos específicos

2. **Servicios Bien Definidos**:
   - Especificar entregables exactos
   - Definir criterios de aceptación
   - Establecer fechas realistas

3. **Términos de Pago Claros**:
   - Usar términos predefinidos
   - Especificar condiciones especiales
   - Incluir penalizaciones por retraso

#### Checklist de Calidad

**Antes de Enviar:**
- [ ] Todos los campos obligatorios completados
- [ ] Servicios con precios correctos
- [ ] Fechas coherentes y realistas
- [ ] Anexos requeridos incluidos
- [ ] Términos de pago definidos
- [ ] Descripción clara y completa
- [ ] Cliente y empresa correctos

### Gestión de Servicios

#### Especificaciones Técnicas

**Elementos a Incluir:**
- Requerimientos técnicos detallados
- Herramientas y tecnologías
- Estándares de calidad
- Cronograma de entregas
- Criterios de aceptación

**Formato Recomendado:**
```
Especificación Técnica del Servicio
===================================

1. OBJETIVO
   [Descripción del objetivo principal]

2. ALCANCE
   [Qué incluye y qué no incluye]

3. METODOLOGÍA
   [Pasos y metodología a seguir]

4. ENTREGABLES
   [Documentos y productos finales]

5. CRITERIOS DE ACEPTACIÓN
   [Cómo se evaluará el resultado]

6. CRONOGRAMA
   [Fechas de entrega y revisiones]

7. RESPONSABILIDADES
   [Qué hace cada parte]
```

### Gestión de Anexos

#### Nomenclatura de Archivos

**Convención de Nombres:**
```
[Contrato]_[TipoAnexo]_[Version]_[Fecha]

Ejemplos:
CON-001_Especificaciones_v1.0_20251026.pdf
CON-001_Cronograma_v2.1_20251025.xlsx
CON-001_TerminosLegales_v1.0_20251024.docx
```

#### Control de Versiones

**Mejores Prácticas:**
- Numerar versiones claramente
- Incluir fecha en versión
- Describir cambios en cada versión
- Mantener historial de cambios
- Aprobar versión antes de usar

### Flujo de Trabajo Eficiente

#### Proceso Estándar

1. **Creación** (1-2 días):
   - Reunión con cliente
   - Definición de servicios
   - Propuesta económica
   - Creación de contrato en borrador

2. **Revisión** (2-3 días):
   - Revisión interna
   - Ajustes según feedback
   - Aprobación por manager
   - Envío al cliente

3. **Confirmación** (3-5 días):
   - Cliente revisa propuesta
   - Negociación de términos
   - Firma del contrato
   - Confirmación oficial

4. **Ejecución** (según contrato):
   - Inicio de servicios
   - Seguimiento regular
   - Entregas parciales
   - Control de calidad

5. **Finalización** (1-2 días):
   - Entrega final
   - Aceptación del cliente
   - Facturación final
   - Archivo del contrato

#### Responsabilidades por Rol

**Usuario/Consultor:**
- Creación de contratos
- Ejecución de servicios
- Seguimiento diario
- Comunicación con cliente

**Manager/Supervisor:**
- Aprobación de contratos
- Control de calidad
- Gestión de equipo
- Resolución de problemas

**Cliente:**
- Provisión de información
- Aprobación de entregables
- Pago según términos
- Feedback y evaluación

### Comunicación Efectiva

#### Con el Cliente

**Frecuencia de Comunicación:**
- **Inicio**: Reunión de kick-off
- **Durante**: Actualizaciones semanales
- **Hitos**: Notificación de entregas
- **Final**: Entrega y evaluación

**Canales de Comunicación:**
- Email para comunicación formal
- Portal para documentos
- Reuniones para decisiones importantes
- Llamadas para temas urgentes

#### Interna del Equipo

**Reuniones de Seguimiento:**
- **Diarias**: Status de contratos activos
- **Semanales**: Revisión de avances
- **Mensuales**: Análisis de métricas
- **Trimestrales**: Revisión estratégica

**Herramientas de Comunicación:**
- Actividades en Odoo
- Email automático
- Notificaciones push
- Reportes periódicos

### Gestión de Riesgos

#### Riesgos Comunes

**Retrasos en Entregas:**
- Causas: Información incompleta, cambios de alcance
- Prevención: Cronograma realista, aprobaciones claras
- Mitigación: Comunicación temprana, escalamiento

**Problemas de Calidad:**
- Causas: Especificaciones imprecisas, falta de revisiones
- Prevención: Criterios claros, revisiones frecuentes
- Mitigación: Planes de corrección, recursos adicionales

**Cancelaciones:**
- Causas: Cambios en necesidades, problemas presupuestarios
- Prevención: Contratos claros, flexibilidad
- Mitigación: Facturación parcial, buenas relaciones

#### Planes de Contingencia

**Escalamiento de Problemas:**
```
Nivel 1: Usuario/Consultor
Nivel 2: Manager/Supervisor
Nivel 3: Director/Gerencia
Nivel 4: Dirección General
```

**Recursos de Respaldo:**
- Personal adicional
- Subcontratistas
- Herramientas alternativas
- Flexibilidad en cronograma

### Mejora Continua

#### Recopilación de Feedback

**Fuentes de Feedback:**
- Cliente al finalizar contrato
- Equipo interno mensual
- Análisis de métricas trimestral
- Auditorías de calidad

**Métricas de Seguimiento:**
- Tiempo de ciclo de contrato
- Satisfacción del cliente
- Tasa de cancelación
- Rentabilidad por servicio

#### Acciones de Mejora

**Ciclo de Mejora Continua:**
1. **Medir**: Recopilar datos y métricas
2. **Analizar**: Identificar patrones y problemas
3. **Planificar**: Definir acciones de mejora
4. **Implementar**: Ejecutar mejoras
5. **Verificar**: Medir impacto de cambios

---

**Fecha de última actualización**: 26 de octubre de 2025
**Versión del manual**: 1.0.0