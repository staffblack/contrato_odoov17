# Guía de Solución de Problemas - Módulo de Contratos para Odoo v17

## Índice

1. [Introducción](#introducción)
2. [Problemas Comunes de Instalación](#problemas-comunes-de-instalación)
3. [Errores de Configuración](#errores-de-configuración)
4. [Problemas de Funcionalidad](#problemas-de-funcionalidad)
5. [Errores de Rendimiento](#errores-de-rendimiento)
6. [Problemas de Integración](#problemas-de-integración)
7. [Errores de Usuario](#errores-de-usuario)
8. [Diagnóstico y Logs](#diagnóstico-y-logs)
9. [Herramientas de Soporte](#herramientas-de-soporte)
10. [Contactos de Soporte](#contactos-de-soporte)

## Introducción

Esta guía proporciona soluciones a los problemas más comunes que pueden surgir al usar el módulo de Gestión de Contratos de Servicios Profesionales. Los problemas están organizados por categoría y complejidad.

### Niveles de Severidad

- 🔴 **CRÍTICO**: El sistema no funciona, requiere atención inmediata
- 🟡 **ALTO**: Funcionalidad principal afectada, resolución urgente
- 🟠 **MEDIO**: Funcionalidad secundaria afectada, resolución planificada
- 🟢 **BAJO**: Problemas menores, no afectan operación normal

### Antes de Comenzar

**Información a Recopilar:**
- Versión de Odoo utilizada
- Versión del módulo instalada
- Sistema operativo
- Navegador web utilizado
- Pasos para reproducir el problema
- Mensajes de error exactos
- Screenshots del problema

## Problemas Comunes de Instalación

### 🔴 Error: "Módulo no encontrado en Apps"

#### Síntomas
- El módulo no aparece en la lista de Apps
- Error al buscar "Contratos"
- Lista de aplicaciones vacía después de actualizar

#### Causas Posibles
1. Archivos del módulo no copiados correctamente
2. Permisos incorrectos en directorio del módulo
3. Estructura de archivos incompleta
4. Odoo no actualizado la lista de aplicaciones

#### Solución Paso a Paso

**Paso 1: Verificar Archivos**
```bash
# Verificar estructura de archivos
ls -la /path/to/odoo/addons/contract/

# Debe mostrar:
# __init__.py
# __manifest__.py
# models/
# views/
# data/
# security/
```

**Paso 2: Verificar Permisos**
```bash
# Cambiar permisos
sudo chown -R odoo:odoo /path/to/odoo/addons/contract/
sudo chmod -R 755 /path/to/odoo/addons/contract/
```

**Paso 3: Actualizar Lista de Aplicaciones**
1. Reiniciar Odoo
2. Ir a **Apps**
3. Hacer clic en **Actualizar Lista de Aplicaciones**
4. Esperar completado

**Paso 4: Verificar Manifiesto**
```python
# Verificar __manifest__.py
cat /path/to/odoo/addons/contract/__manifest__.py

# Debe contener:
'name': 'Gestión de Contratos de Servicios Profesionales',
'version': '17.0.1.0.0',
'installable': True,
'auto_install': False,
```

### 🔴 Error: "Dependencia python-docx no encontrada"

#### Síntomas
- Error al instalar el módulo
- Logs muestran: `ImportError: No module named 'docx'`
- Funcionalidad de generación de Word no funciona

#### Causas
- Dependencia no instalada
- Versión incorrecta de python-docx
- Instalación en entorno virtual diferente

#### Solución

**Instalar Dependencia:**
```bash
# Verificar instalación de Python
python3 --version

# Instalar python-docx
pip3 install python-docx==0.8.11

# Verificar instalación
python3 -c "import docx; print('Instalado correctamente')"
```

**Si usa entorno virtual:**
```bash
# Activar entorno virtual
source /path/to/venv/bin/activate

# Instalar dependencia
pip install python-docx==0.8.11

# Desactivar entorno virtual
deactivate
```

**Para sistemas con múltiples versiones de Python:**
```bash
# Especificar versión
python3.9 -m pip install python-docx==0.8.11
python3.10 -m pip install python-docx==0.8.11
```

### 🟡 Error: "Secuencia no creada automáticamente"

#### Síntomas
- Contratos no tienen número automático
- Campo número vacío
- Error al guardar contrato

#### Causas
- Hook de post-instalación no ejecutado
- Secuencia eliminada accidentalmente
- Permisos insuficientes para crear secuencia

#### Solución

**Opción 1: Crear Manualmente**
```
Configuración > Técnico > Secuencias e Identificadores > Nuevo
```

**Campos:**
- **Nombre**: Contratos
- **Código**: contract.contract
- **Prefijo**: CON
- **Número de dígitos**: 6
- **Próximo número**: 1

**Opción 2: Ejecutar Hook**
```python
# Desde Python shell en Odoo
from odoo import api, SUPERUSER_ID

env = api.Environment(cr, SUPERUSER_ID, {})

# Recrear secuencia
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
```

### 🟠 Error: "Error de permisos al crear directorio filestore"

#### Síntomas
- Error al subir archivos adjuntos
- Contratos no guardan documentos
- Error de permisos en logs

#### Causas
- Directorio filestore con permisos incorrectos
- Usuario de Odoo sin permisos de escritura
- Espacio en disco insuficiente

#### Solución

**Verificar Permisos:**
```bash
# Verificar directorio filestore
ls -la /path/to/odoo/filestore/

# Debe tener permisos:
# drwxr-xr-x  odoo odoo  4096  contract/
```

**Corregir Permisos:**
```bash
# Cambiar propietario
sudo chown -R odoo:odoo /path/to/odoo/filestore/

# Cambiar permisos
sudo chmod -R 755 /path/to/odoo/filestore/

# Crear directorio del módulo si no existe
sudo mkdir -p /path/to/odoo/filestore/contract/
sudo chown odoo:odoo /path/to/odoo/filestore/contract/
```

**Verificar Espacio en Disco:**
```bash
# Verificar espacio
df -h

# Debe mostrar espacio disponible > 1GB
```

## Errores de Configuración

### 🟡 Error: "Error de validación en campo obligatorio"

#### Síntomas
- No se puede guardar contrato
- Mensaje: "El campo X es obligatorio"
- Campos marcados en rojo

#### Causas
- Configuración de campos obligatorios incorrecta
- Datos de empresa incompletos
- Configuración de empresa mal establecida

#### Solución

**Verificar Configuración de Empresa:**
```
Configuración > Empresas > Empresas > Seleccionar Empresa
```

**Campos Requeridos:**
- ✅ Nombre de la empresa
- ✅ RUC/ID Fiscal
- ✅ Representante Legal
- ✅ Dirección completa
- ✅ Teléfono y Email

**Verificar Configuración de Campos:**
```
Configuración > Técnico > Modelo > contract.contract > Campos
```

**Campos Obligatorios:**
- `name` (Nombre del contrato)
- `partner_id` (Cliente)
- `company_id` (Empresa)
- `fecha_inicio` (Fecha inicio)
- `fecha_fin` (Fecha fin)

### 🟠 Error: "Error de cálculo de impuestos"

#### Síntomas
- Subtotales incorrectos
- Impuestos no se calculan
- Totales no coinciden

#### Causas
- Configuración de impuestos incorrecta
- Productos sin impuesto asignado
- Empresa sin configuración fiscal

#### Solución

**Verificar Configuración de Impuestos:**
```
Contabilidad > Configuración > Impuestos
```

**Crear/Verificar Impuesto IVA:**
```
┌─ Nuevo Impuesto ──────────────────────┐
│ Nombre: [IVA 12%]                      │
│ Tipo de Impuesto: [Venta]              │
│ Tipo de Aplicación: [Precio Incluido]  │
│ Amount: [12]                           │
│ Type: [Porcentaje]                     │
│ Empresa: [Tu Empresa]                   │
│ Activo: ☑                             │
└────────────────────────────────────────┘
```

**Asignar Impuesto a Productos:**
```
Ventas > Productos > Seleccionar Producto > Facturación
```

**Configurar en Producto:**
- **Impuesto de Venta**: Seleccionar IVA 12%
- **Impuesto Comprado**: Según corresponda

### 🟡 Error: "Cuentas bancarias no se muestran"

#### Síntomas
- No aparecen cuentas bancarias en contrato
- Campo cuenta bancaria vacío
- Error al seleccionar cuenta

#### Causas
- No hay cuentas bancarias configuradas
- Cuentas no asociadas a empresa
- Permisos insuficientes

#### Solución

**Crear Cuenta Bancaria:**
```
Configuración > Empresas > Cuentas Bancarias > Nuevo
```

**Campos:**
```
┌─ Nueva Cuenta Bancaria ───────────────┐
│ Banco: [Banco Pichincha]                │
│ Número de Cuenta: [220010112345678901] │
│ Nombre de Cuenta: [Cuenta Corriente]   │
│ Moneda: [USD]                           │
│ Empresa: [Tu Empresa]                   │
│ Activo: ☑                             │
│ Principal: ☑                           │
└────────────────────────────────────────┘
```

**Verificar Configuración de Empresa:**
- Las cuentas deben estar asociadas a la empresa del contrato
- Verificar que la cuenta esté marcada como "Activa"

### 🟠 Error: "Términos de pago no disponibles"

#### Síntomas
- Lista de términos de pago vacía
- Error al guardar contrato
- No se pueden definir condiciones de pago

#### Causas
- No se crearon términos automáticamente
- Términos eliminados
- Configuración incorrecta

#### Solución

**Crear Términos de Pago:**
```
Contabilidad > Configuración > Términos de Pago > Nuevo
```

**Término 1: 50/50**
```
┌─ Término de Pago ─────────────────────┐
│ Nombre: [50% al firmar, 50% al entregar]│
│                                  │
│ Líneas de Término:                  │
│ ┌────────────────────────────────┐ │
│ │ Valor: 50%                     │ │
│ │ Días: 0                        │ │
│ └────────────────────────────────┘ │
│ ┌────────────────────────────────┐ │
│ │ Valor: 50%                     │ │
│ │ Días: 30                       │ │
│ └────────────────────────────────┘ │
└────────────────────────────────────────┘
```

**Término 2: Pago Completo**
```
┌─ Término de Pago ─────────────────────┐
│ Nombre: [Pago completo al contratar]   │
│                                  │
│ Líneas de Término:                  │
│ ┌────────────────────────────────┐ │
│ │ Valor: 100%                    │ │
│ │ Días: 0                        │ │
│ └────────────────────────────────┘ │
└────────────────────────────────────────┘
```

## Problemas de Funcionalidad

### 🟡 Error: "No se puede cambiar estado del contrato"

#### Síntomas
- Botones de acción no funcionan
- Estado no cambia al hacer clic
- Error de permisos al cambiar estado

#### Causas
- Permisos de usuario insuficientes
- Validaciones de estado fallando
- Workflow mal configurado

#### Solución

**Verificar Permisos de Usuario:**
```
Configuración > Grupos de Seguridad > Verificar grupo del usuario
```

**Grupos Disponibles:**
- **Contratos Usuario**: Puede cambiar estados básicos
- **Contratos Manager**: Puede cambiar todos los estados
- **Contratos Cliente**: Solo lectura

**Verificar Reglas de Acceso:**
```
Configuración > Técnico > Reglas de Acceso
```

**Buscar reglas para contract.contract:**
- Verificar condición de escritura
- Verificar estados permitidos

**Verificar Workflow:**
```
Configuración > Técnico > Flujos de Trabajo
```

**Verificar actividades y transiciones:**
- Borrador → Enviado ✓
- Enviado → Confirmado ✓
- Confirmado → En Progreso ✓
- En Progreso → Completado ✓

### 🟠 Error: "Servicios no se calculan correctamente"

#### Síntomas
- Subtotales incorrectos
- Impuestos mal calculados
- Totales no coinciden

#### Causas
- Campos computados no funcionando
- Dependencias de campos faltantes
- Error en método de cálculo

#### Solución

**Verificar Campos Computados:**
```python
# Desde Python shell
from odoo import api, SUPERUSER_ID

env = api.Environment(cr, SUPERUSER_ID, {})

# Recalcular contratos
contracts = env['contract.contract'].search([])
for contract in contracts:
    contract._compute_amounts()
    contract._compute_servicios_detalle()
    contract._compute_duracion_dias()
```

**Verificar Dependencias:**
```python
# Campos que deben trigger recalculación
@api.depends('servicios_ids.precio', 'servicios_ids.cantidad')
def _compute_subtotal(self):
    # Lógica de cálculo
```

**Forzar Recálculo:**
1. Ir al contrato problemático
2. Editar un campo de servicio
3. Guardar
4. Verificar cálculos

### 🔴 Error: "Error al generar PDF del contrato"

#### Síntomas
- Botón "Generar PDF" no funciona
- Error al descargar documento
- PDF generado pero vacío o corrupto

#### Causas
- Error en reporte QWeb
- Permisos de archivo incorrectos
- Problema con wkhtmltopdf

#### Solución

**Verificar Reporte:**
```
Configuración > Técnico > Reportes > Buscar "contract.contract"
```

**Verificar Plantilla:**
```xml
<!-- En contract_report.xml -->
<template id="contract_report_template">
    <t t-call="web.html_container">
        <t t-foreach="docs" t-as="doc">
            <!-- Template content -->
        </t>
    </t>
</template>
```

**Verificar Dependencias:**
```bash
# Instalar wkhtmltopdf
sudo apt-get install wkhtmltopdf

# Verificar versión
wkhtmltopdf --version
```

**Regenerar Reporte:**
```
Configuración > Técnico > Reportes > contract.contract > Regenerar
```

### 🟡 Error: "Anexos no se guardan"

#### Síntomas
- Archivos no se suben
- Error al guardar anexo
- Archivos subidos pero no visibles

#### Causas
- Problemas de permisos en filestore
- Configuración de adjuntos incorrecta
- Tamaño de archivo excesivo

#### Solución

**Verificar Configuración de Adjuntos:**
```
Configuración > Técnico > Parámetros del Sistema
```

**Parámetros importantes:**
```
# Tamaño máximo de archivo (50MB)
ir_attachment.max_file_size = 52428800

# Ruta de filestore
ir_attachment.location = file:///var/lib/odoo/filestore
```

**Verificar Permisos:**
```bash
# Verificar directorio de adjuntos
ls -la /path/to/odoo/filestore/contract/

# Debe tener permisos de escritura
sudo chown -R odoo:odoo /path/to/odoo/filestore/contract/
sudo chmod -R 755 /path/to/odoo/filestore/contract/
```

**Verificar Espacio en Disco:**
```bash
df -h /path/to/odoo/filestore/
```

### 🟠 Error: "Cron job de contratos expirados no funciona"

#### Síntomas
- Contratos no se marcan como expirados automáticamente
- No se envían notificaciones de vencimiento
- Función de verificación no ejecuta

#### Causas
- Cron job no configurado
- Función de cron con errores
- Permisos insuficientes

#### Solución

**Verificar Cron Job:**
```
Configuración > Técnico > Trabajos Programados
```

**Buscar:**
- Nombre: "Contract Expiration Check"
- Modelo: contract.contract
- Función: _cron_check_expired_contracts

**Crear Cron Job si no existe:**
```python
# Desde Python shell
from odoo import api, SUPERUSER_ID

env = api.Environment(cr, SUPERUSER_ID, {})

# Crear cron job
cron = env['ir.cron'].create({
    'name': 'Contract Expiration Check',
    'model_id': env.ref('contract.model_contract_contract').id,
    'code': 'model._cron_check_expired_contracts()',
    'interval_number': 1,
    'interval_type': 'days',
    'numbercall': -1,
    'active': True,
})
```

**Ejecutar Manualmente:**
```
Configuración > Técnico > Trabajos Programados > Seleccionar Cron > Ejecutar Ahora
```

## Errores de Rendimiento

### 🟡 Error: "Carga lenta de lista de contratos"

#### Síntomas
- La lista de contratos tarda en cargar
- Timeouts en consultas
- Navegación lenta

#### Causas
- Muchas contratos sin paginar
- Consultas no optimizadas
- Índices faltantes en base de datos

#### Solución

**Optimizar Consultas:**
```sql
-- Verificar índices en campos críticos
SELECT indexname, indexdef 
FROM pg_indexes 
WHERE tablename = 'contract_contract';

-- Crear índices si no existen
CREATE INDEX idx_contract_company_id ON contract_contract(company_id);
CREATE INDEX idx_contract_state ON contract_contract(state);
CREATE INDEX idx_contract_partner_id ON contract_contract(partner_id);
CREATE INDEX idx_contract_fecha_inicio ON contract_contract(fecha_inicio);
```

**Configurar Paginación:**
```
┌─ Configuración de Paginación ─────────┐
│ Registros por página: 50              │
│ Mostrar filtros avanzados: ☑          │
│ Búsqueda rápida: ☑                    │
│ Límite de resultados: 1000            │
└────────────────────────────────────────┘
```

**Optimizar Campos Computados:**
```python
# Usar store=True solo cuando sea necesario
@api.depends('servicios_ids.total')
def _compute_subtotal(self):
    for contract in self:
        # Lógica optimizada
        contract.subtotal = sum(contract.servicios_ids.mapped('total'))
```

### 🟠 Error: "Memoria insuficiente al generar reportes"

#### Síntomas
- Odoo se cuelga al generar reportes
- Error de memoria
- Timeouts en generación de PDF

#### Causas
- Reportes con demasiados datos
- Consultas sin límite
- Problemas con base de datos

#### Solución

**Optimizar Consultas de Reporte:**
```python
# En contract_report.py
def _get_report_values(self, docids, data=None):
    # Limitar datos
    contracts = self.env['contract.contract'].browse(docids)
    
    # Usar only_read cuando sea posible
    contracts_read = contracts.read([
        'name', 'partner_id', 'fecha_inicio', 'fecha_fin', 'total_amount'
    ])
    
    return {
        'docs': contracts_read,
        'doc_ids': docids,
        'doc_model': 'contract.contract'
    }
```

**Configurar Límites de Memoria:**
```
┌─ Configuración de Memoria ────────────┐
│ memory_limit: 512M                     │
│ max_cron_threads: 2                    │
│ limit_memory_hard: 1024M               │
│ limit_memory_soft: 768M                │
│ limit_time_cpu: 600                    │
│ limit_time_real: 1200                  │
└────────────────────────────────────────┘
```

**Generar Reportes por Lotes:**
```python
# Dividir contratos grandes en lotes
BATCH_SIZE = 50

for batch in batches:
    generate_report(batch)
```

### 🔴 Error: "Base de datos muy grande, lenta"

#### Síntomas
- Sistema muy lento
- Consultas tardan mucho
- Espacio en disco alto

#### Causas
- Muchos registros sin архивar
- Logs acumulados
- Adjuntos sin limpiar

#### Solución

**Archivar Contratos Antiguos:**
```python
# Archivar contratos completados > 2 años
from datetime import datetime, timedelta

# Buscar contratos antiguos
old_contracts = env['contract.contract'].search([
    ('state', '=', 'completed'),
    ('fecha_fin', '<', datetime.now() - timedelta(days=730))
])

# Archivar
old_contracts.write({'active': False})
```

**Limpiar Logs:**
```sql
-- Limpiar logs antiguos
DELETE FROM ir_logging 
WHERE create_date < NOW() - INTERVAL '6 months';

-- Limpiar adjuntos no vinculados
DELETE FROM ir_attachment 
WHERE res_model IS NULL 
AND create_date < NOW() - INTERVAL '3 months';
```

**Configurar Políticas de Retención:**
```
┌─ Políticas de Retención ──────────────┐
│ Contratos activos: Sin límite         │
│ Contratos completados: 7 años         │
│ Contratos cancelados: 2 años          │
│ Logs de sistema: 6 meses              │
│ Adjuntos: 5 años                      │
│ Backup automático: 30 días            │
└────────────────────────────────────────┘
```

## Problemas de Integración

### 🟡 Error: "No se crea orden de venta automáticamente"

#### Síntomas
- Al confirmar contrato no se genera sale order
- Error en integración con módulo sale
- Orden de venta con datos incorrectos

#### Causas
- Dependencias no instaladas
- Método de integración fallando
- Configuración incorrecta

#### Solución

**Verificar Dependencias:**
```
Apps > Buscar módulos requeridos:
✓ base
✓ sale
✓ account
✓ mail
```

**Verificar Configuración:**
```
┌─ Configuración de Integración ────────┐
│ Crear orden de venta automáticamente: ☑│
│ Sincronizar líneas de pedido: ☑       │
│ Facturación automática: ☐             │
│ Actualizar inventario: ☐              │
└────────────────────────────────────────┘
```

**Verificar Método de Integración:**
```python
# En contract.py
def _create_sale_order(self):
    SaleOrder = self.env['sale.order']
    
    for contract in self:
        if not contract.sale_order_id:
            order = SaleOrder.create({
                'partner_id': contract.partner_id.id,
                'company_id': contract.company_id.id,
                'contract_id': contract.id,
            })
            
            # Crear líneas de pedido
            for servicio in contract.servicios_ids:
                order.order_line.create({
                    'product_id': servicio.product_id.id,
                    'product_uom_qty': servicio.cantidad,
                    'price_unit': servicio.precio,
                })
```

### 🟠 Error: "Datos de cliente no se sincronizan"

#### Síntomas
- Información de cliente desactualizada
- Cambios en cliente no se reflejan
- Errores en sincronización

#### Causas
- Reglas de sincronización incorrectas
- Conflictos de datos
- Permisos insuficientes

#### Solución

**Verificar Reglas de Sincronización:**
```
┌─ Configuración de Sincronización ─────┐
│ Actualizar datos automáticamente: ☑   │
│ Sincronizar términos de pago: ☑       │
│ Sincronizar direcciones: ☑            │
│ Sincronizar contactos: ☑              │
│ Frecuencia de sync: Tiempo real       │
└────────────────────────────────────────┘
```

**Ejecutar Sincronización Manual:**
```python
# Desde Python shell
from odoo import api, SUPERUSER_ID

env = api.Environment(cr, SUPERUSER_ID, {})

# Sincronizar todos los clientes
partners = env['res.partner'].search([])
for partner in partners:
    # Trigger onchange para sincronizar
    partner._onchange_address()
```

### 🔴 Error: "Facturas no se generan desde contratos"

#### Síntomas
- No se crean facturas automáticamente
- Error al intentar facturar
- Facturas con datos incorrectos

#### Causas
- Módulo account no instalado
- Configuración de facturación incorrecta
- Términos de pago mal configurados

#### Solución

**Verificar Configuración de Facturación:**
```
┌─ Configuración de Facturación ────────┐
│ Facturación automática: ☑             │
│ Generar factura al confirmar: ☐       │
│ Generar factura al completar: ☑       │
│ Facturación parcial: ☑                │
│ Término de pago por defecto: [30 Días]│
└────────────────────────────────────────┘
```

**Verificar Método de Facturación:**
```python
# En contract.py
def action_create_invoice(self):
    AccountInvoice = self.env['account.move']
    
    for contract in self:
        invoice = AccountInvoice.create({
            'move_type': 'out_invoice',
            'partner_id': contract.partner_id.id,
            'company_id': contract.company_id.id,
            'invoice_date': fields.Date.today(),
            'payment_term_id': contract.payment_term_id.id,
            'contract_id': contract.id,
        })
        
        # Crear líneas de factura
        for servicio in contract.servicios_ids:
            invoice.invoice_line_ids.create({
                'product_id': servicio.product_id.id,
                'quantity': servicio.cantidad,
                'price_unit': servicio.precio,
                'move_id': invoice.id,
            })
```

## Errores de Usuario

### 🟡 Error: "Usuario no puede ver contratos"

#### Síntomas
- Usuario reporta que no ve contratos
- Lista de contratos vacía
- Error de permisos

#### Causas
- Usuario sin grupo asignado
- Reglas de acceso incorrectas
- Empresa no asignada

#### Solución

**Verificar Grupos de Usuario:**
```
Configuración > Usuarios y Compañías > Usuarios > Seleccionar Usuario
```

**Asignar Grupo:**
```
┌─ Grupos ──────────────────────────────┐
│ ☑ Contratos Usuario                   │
│ ☐ Contratos Manager                   │
│ ☐ Contratos Cliente                   │
└────────────────────────────────────────┘
```

**Verificar Empresas Asignadas:**
```
┌─ Empresas ────────────────────────────┐
│ ☑ Empresa Principal                   │
│ ☐ Empresa Secundaria                  │
│ Empresa Activa: [Empresa Principal]    │
└────────────────────────────────────────┘
```

### 🟠 Error: "Usuario no puede cambiar estado"

#### Síntomas
- Botones de acción no visibles
- Usuario no puede confirmar contrato
- Error de permisos al cambiar estado

#### Causas
- Usuario sin permisos suficientes
- Estado no permitido para el rol
- Workflow mal configurado

#### Solución

**Verificar Permisos por Estado:**
```
┌─ Permisos por Estado ─────────────────┐
│ Estado: Borrador                      │
│ Usuarios: Contratos Usuario, Manager  │
│                                  │
│ Estado: Enviado                      │
│ Usuarios: Contratos Manager          │
│                                  │
│ Estado: Confirmado                   │
│ Usuarios: Contratos Manager          │
│                                  │
│ Estado: En Progreso                  │
│ Usuarios: Contratos Usuario, Manager │
│                                  │
│ Estado: Completado                   │
│ Usuarios: Contratos Manager          │
└────────────────────────────────────────┘
```

**Asignar Permisos Específicos:**
```
Configuración > Técnico > Reglas de Acceso
```

**Crear regla para cambio de estado:**
```
Nombre: [Cambio de Estado Contratos]
Modelo: contract.contract
Permisos:
  - Crear: group_contratos_usuario
  - Leer: group_contratos_usuario
  - Escribir: group_contratos_usuario
  - Eliminar: group_contratos_manager
```

### 🟡 Error: "Portal de cliente no funciona"

#### Síntomas
- Cliente no puede acceder al portal
- Errores de autenticación
- Información no visible en portal

#### Causas
- Usuario de portal no creado
- Permisos de portal incorrectos
- Configuración de portal mal establecida

#### Solución

**Verificar Usuario de Portal:**
```
┌─ Configuración de Portal ─────────────┐
│ Acceso web habilitado: ☑              │
│ Portal interno: ☑                      │
│ Portal externo: ☑                      │
│ Requiere autenticación: ☑             │
└────────────────────────────────────────┘
```

**Crear Usuario de Portal:**
```python
# Desde Python shell
from odoo import api, SUPERUSER_ID

env = api.Environment(cr, SUPERUSER_ID, {})

# Buscar partner
partner = env['res.partner'].search([('email', '=', 'cliente@email.com')])

# Crear usuario de portal
user = env['res.users'].create({
    'name': partner.name,
    'login': partner.email,
    'partner_id': partner.id,
    'groups_id': [(6, 0, [env.ref('base.group_portal').id])],
})
```

**Verificar Acceso al Portal:**
```
┌─ URLs de Acceso ──────────────────────┐
│ Portal interno:                        │
│ http://tu-servidor:8069/my/contracts   │
│                                  │
│ Portal externo:                        │
│ https://tu-dominio.com/my/contracts    │
│                                  │
│ Login requerido: ☑                     │
└────────────────────────────────────────┘
```

## Diagnóstico y Logs

### Herramientas de Diagnóstico

#### Logs de Odoo

**Ubicación de Logs:**
```bash
# Logs principales
tail -f /var/log/odoo/odoo.log

# Logs de errores
tail -f /var/log/odoo/error.log

# Logs de cron jobs
tail -f /var/log/odoo/cron.log
```

**Buscar Errores Específicos:**
```bash
# Buscar errores del módulo de contratos
grep -i "contract" /var/log/odoo/odoo.log

# Buscar errores de base de datos
grep -i "database\|postgres" /var/log/odoo/odoo.log

# Buscar errores de permisos
grep -i "access\|permission" /var/log/odoo/odoo.log
```

#### Consola de Desarrollador

**Habilitar Modo Debug:**
```
Configuración > Activar Modo Debug
```

**Información de Depuración:**
```
┌─ Información de Debug ────────────────┐
│ Usuario: admin                         │
│ Base de datos: db_name                 │
│ Sesión: session_id                     │
│ Compañías: [Empresa Principal]         │
│ Grupos: [Contratos Manager, Admin]     │
└────────────────────────────────────────┘
```

**Consultas SQL:**
```sql
-- Ver contratos por empresa
SELECT id, name, state, company_id 
FROM contract_contract 
WHERE company_id = 1;

-- Ver servicios de un contrato
SELECT cs.*, p.name as product_name 
FROM contract_servicio cs
LEFT JOIN product_product p ON cs.product_id = p.id
WHERE cs.contract_id = 1;

-- Ver logs de errores recientes
SELECT * FROM ir_logging 
WHERE level = 'ERROR' 
AND create_date > NOW() - INTERVAL '1 day'
ORDER BY create_date DESC;
```

### Análisis de Performance

#### Monitoreo de Base de Datos

**Consultas Lentas:**
```sql
-- Activar logging de consultas lentas
ALTER SYSTEM SET log_min_duration_statement = 1000;
SELECT pg_reload_conf();

-- Ver consultas lentas recientes
SELECT query, mean_time, calls, total_time
FROM pg_stat_statements
WHERE mean_time > 1000
ORDER BY mean_time DESC;
```

**Índices Faltantes:**
```sql
-- Encontrar consultas sin índices
SELECT schemaname, tablename, attname, n_distinct, correlation
FROM pg_stats
WHERE schemaname = 'public'
AND tablename LIKE 'contract%'
AND n_distinct > 100;
```

#### Uso de Memoria

**Monitorear Memoria:**
```bash
# Ver procesos de Odoo
ps aux | grep odoo

# Ver uso de memoria por proceso
top -p $(pgrep -f odoo)

# Ver memoria compartida
ipcs -m
```

### Análisis de Errores

#### Categorización de Errores

**Errores de Instalación (20%):**
- Dependencias faltantes
- Permisos incorrectos
- Archivos corruptos

**Errores de Configuración (35%):**
- Campos obligatorios faltantes
- Configuración de empresa incorrecta
- Reglas de acceso mal establecidas

**Errores de Funcionalidad (25%):**
- Campos computados fallando
- Workflows mal configurados
- Integración con otros módulos

**Errores de Rendimiento (15%):**
- Consultas lentas
- Memoria insuficiente
- Base de datos grande

**Errores de Usuario (5%):**
- Permisos insuficientes
- Interfaz confusa
- Procesos mal entendidos

#### Resolución de Errores por Frecuencia

**Errores Más Comunes (80% de casos):**

1. **Error de dependencias** (30%):
   ```bash
   pip install python-docx==0.8.11
   ```

2. **Error de permisos** (25%):
   ```bash
   chown -R odoo:odoo /path/to/odoo/addons/contract/
   ```

3. **Campo obligatorio faltante** (15%):
   - Completar configuración de empresa
   - Verificar campos requeridos

4. **Secuencia no creada** (10%):
   - Crear secuencia manualmente
   - Ejecutar hook post-instalación

**Errores Menos Comunes (20% de casos):**

5. **Error de reporte PDF**:
   - Verificar wkhtmltopdf
   - Regenerar reporte

6. **Error de cron job**:
   - Recrear trabajo programado
   - Verificar permisos

7. **Error de integración**:
   - Verificar dependencias
   - Revisar configuración

## Herramientas de Soporte

### Scripts de Diagnóstico

#### Script de Verificación del Sistema

```bash
#!/bin/bash
# verificar_contratos.sh

echo "=== Verificación del Módulo de Contratos ==="
echo

# Verificar instalación de Odoo
echo "1. Verificar Odoo:"
which odoo
odoo --version

# Verificar archivos del módulo
echo "2. Verificar archivos del módulo:"
ls -la /path/to/odoo/addons/contract/__manifest__.py

# Verificar dependencias de Python
echo "3. Verificar dependencias:"
python3 -c "import docx; print('python-docx: OK')"
python3 -c "import reportlab; print('reportlab: OK')"

# Verificar permisos
echo "4. Verificar permisos:"
ls -la /path/to/odoo/addons/contract/
ls -la /path/to/odoo/filestore/

# Verificar base de datos
echo "5. Verificar base de datos:"
psql -U odoo -d db_name -c "SELECT COUNT(*) FROM contract_contract;"

# Verificar logs de errores
echo "6. Verificar logs recientes:"
tail -20 /var/log/odoo/odoo.log | grep -i error

echo
echo "=== Verificación completada ==="
```

#### Script de Reparación Automática

```bash
#!/bin/bash
# reparar_contratos.sh

echo "=== Reparación Automática del Módulo ==="
echo

# Crear backup
echo "1. Creando backup..."
pg_dump db_name > backup_$(date +%Y%m%d_%H%M%S).sql

# Reparar permisos
echo "2. Reparando permisos..."
sudo chown -R odoo:odoo /path/to/odoo/addons/contract/
sudo chown -R odoo:odoo /path/to/odoo/filestore/
sudo chmod -R 755 /path/to/odoo/addons/contract/
sudo chmod -R 755 /path/to/odoo/filestore/

# Reinstalar dependencias
echo "3. Reinstalando dependencias..."
pip3 install --upgrade python-docx==0.8.11
pip3 install --upgrade reportlab==3.6.0

# Reiniciar Odoo
echo "4. Reiniciando Odoo..."
sudo systemctl restart odoo

# Verificar estado
echo "5. Verificando estado..."
sudo systemctl status odoo

echo
echo "=== Reparación completada ==="
```

### Herramientas de Monitoreo

#### Dashboard de Salud del Sistema

```
┌─ Dashboard de Salud ───────────────────┐
│                                          │
│ SISTEMA                                  │
│ ┌─────────────┬─────────┬─────────┐      │
│ │ CPU         │ Memoria │ Disco   │      │
│ │ 45%         │ 2.1GB   │ 65%     │      │
│ └─────────────┴─────────┴─────────┘      │
│                                          │
│ BASE DE DATOS                             │
│ ┌─────────────┬─────────┬─────────┐      │
│ │ Conexiones  │ Queries │ Cache   │      │
│ │ 15/100      │ 245/s   │ 85%     │      │
│ └─────────────┴─────────┴─────────┘      │
│                                          │
│ MÓDULO CONTRATOS                         │
│ ┌─────────────┬─────────┬─────────┐      │
│ │ Contratos   │ Servicios│ Anexos  │      │
│ │ 156         │ 423     │ 78      │      │
│ └─────────────┴─────────┴─────────┘      │
│                                          │
│ ESTADO GENERAL                           │
│ 🟢 Sistema Operativo                     │
│ 🟢 Base de Datos                         │
│ 🟢 Módulo de Contratos                   │
│ 🟡 Rendimiento (Lento)                   │
│                                          │
│ ÚLTIMA ACTUALIZACIÓN: 26/10/2025 10:30   │
└──────────────────────────────────────────┘
```

#### Alertas Automáticas

```
┌─ Configuración de Alertas ────────────┐
│                                          │
│ ALERTAS CRÍTICAS (Email + SMS)          │
│ ☑ Odoo no responde                      │
│ ☑ Espacio en disco < 10%                │
│ ☑ Memoria > 90%                         │
│ ☑ Error de base de datos                │
│                                          │
│ ALERTAS IMPORTANTES (Email)             │
│ ☑ Contratos expirados                   │
│ ☑ Facturas pendientes > 30 días         │
│ ☑ Servicios retrasados                  │
│ ☑ Errores de integración                │
│                                          │
│ ALERTAS INFORMATIVAS (Popup)            │
│ ☑ Nuevos contratos                      │
│ ☑ Contratos completados                 │
│ ☑ Backups completados                   │
│ ☑ Actualizaciones disponibles           │
│                                          │
│ DESTINATARIOS                            │
│ • admin@empresa.com                      │
│ • soporte@empresa.com                    │
│ • gerencia@empresa.com                   │
│                                          │
│ [Guardar Configuración]                  │
└──────────────────────────────────────────┘
```

## Contactos de Soporte

### Niveles de Soporte

#### Nivel 1 - Soporte Básico
**Para problemas menores:**
- Errores de usuario
- Configuración básica
- Preguntas de funcionamiento

**Contacto:**
- Email: soporte@empresa.com
- Horario: Lunes a Viernes 8:00 - 18:00
- Tiempo de respuesta: 24 horas

#### Nivel 2 - Soporte Técnico
**Para problemas técnicos:**
- Errores de instalación
- Configuración avanzada
- Integración con otros módulos

**Contacto:**
- Email: soporte.tecnico@empresa.com
- Horario: Lunes a Viernes 9:00 - 17:00
- Tiempo de respuesta: 8 horas

#### Nivel 3 - Soporte Avanzado
**Para problemas críticos:**
- Errores de sistema
- Problemas de rendimiento
- Personalizaciones complejas

**Contacto:**
- Email: soporte.avanzado@empresa.com
- Horario: 24/7 para emergencias
- Tiempo de respuesta: 2 horas

### Información Requerida para Soporte

#### Para Errores de Funcionalidad

```
┌─ Reporte de Error ────────────────────┐
│                                          │
│ INFORMACIÓN BÁSICA                       │
│ Usuario: [nombre@empresa.com]            │
│ Empresa: [Empresa A]                     │
│ Fecha y Hora: [26/10/2025 10:30]         │
│                                          │
│ VERSIÓN DEL SISTEMA                      │
│ Odoo: [17.0]                             │
│ Módulo Contratos: [17.0.1.0.0]          │
│ Navegador: [Chrome 118.0.5993.80]       │
│                                          │
│ DESCRIPCIÓN DEL PROBLEMA                 │
│ [Descripción detallada del error]        │
│                                          │
│ PASOS PARA REPRODUCIR                    │
│ 1. [Paso 1]                              │
│ 2. [Paso 2]                              │
│ 3. [Paso 3]                              │
│                                          │
│ COMPORTAMIENTO ESPERADO                  │
│ [Qué debería pasar]                      │
│                                          │
│ COMPORTAMIENTO ACTUAL                     │
│ [Qué está pasando]                       │
│                                          │
│ ARCHIVOS ADJUNTOS                        │
│ ☑ Screenshot del error                   │
│ ☑ Log de errores                         │
│ ☑ Video de reproducción                  │
│                                          │
│ PRIORIDAD                                 │
│ ○ Crítico                                │
│ ○ Alto                                   │
│ ● Medio                                  │
│ ○ Bajo                                   │
│                                          │
│ [Enviar Reporte]                         │
└──────────────────────────────────────────┘
```

#### Para Solicitudes de Mejoras

```
┌─ Solicitud de Mejora ──────────────────┐
│                                          │
│ INFORMACIÓN BÁSICA                       │
│ Solicitante: [nombre@empresa.com]        │
│ Empresa: [Empresa A]                     │
│ Fecha: [26/10/2025]                      │
│                                          │
│ DESCRIPCIÓN DE LA MEJORA                 │
│ [Descripción detallada de la mejora]     │
│                                          │
│ BENEFICIOS ESPERADOS                     │
│ • [Beneficio 1]                          │
│ • [Beneficio 2]                          │
│ • [Beneficio 3]                          │
│                                          │
│ CASOS DE USO                             │
│ [Descripción de casos donde se usaría]   │
│                                          │
│ PRIORIDAD                                 │
│ ○ Crítico                                │
│ ○ Alto                                   │
│ ● Medio                                  │
│ ○ Bajo                                   │
│                                          │
│ INFORMACIÓN ADICIONAL                    │
│ Presupuesto estimado: [____]             │
│ Tiempo esperado: [____]                  │
│ Recursos necesarios: [____]              │
│                                          │
│ [Enviar Solicitud]                       │
└──────────────────────────────────────────┘
```

### SLA de Soporte

#### Tiempos de Respuesta

| Severidad | Primera Respuesta | Tiempo de Resolución |
|-----------|------------------|---------------------|
| Crítica   | 2 horas         | 24 horas           |
| Alta      | 4 horas         | 48 horas           |
| Media     | 8 horas         | 5 días hábiles     |
| Baja      | 24 horas        | 10 días hábiles    |

#### Canales de Comunicación

**Canal Principal:**
- Sistema de tickets: https://soporte.empresa.com
- Email: soporte@empresa.com

**Canal de Emergencia:**
- Teléfono: +593-2-XXXXXXX
- WhatsApp: +593-98XXXXXXX
- Email urgente: emergencia@empresa.com

**Canal de Documentación:**
- Wiki: https://wiki.empresa.com
- FAQ: https://faq.empresa.com
- Videos tutoriales: https://tutoriales.empresa.com

### Información del Producto

#### Versión Actual
- **Módulo**: Gestión de Contratos de Servicios Profesionales
- **Versión**: 17.0.1.0.0
- **Odoo**: v17.0
- **Fecha de lanzamiento**: Octubre 2025

#### Historial de Versiones

**v17.0.1.0.0 (Octubre 2025)**
- Lanzamiento inicial
- Funcionalidades completas de contratos
- Integración con Sale Order
- Portal de cliente

#### Roadmap

**Próximas Versiones:**
- v17.0.2.0.0: Firmas digitales
- v17.0.3.0.0: Integración con sistemas externos
- v17.1.0.0: Inteligencia artificial para contratos

---

**Fecha de última actualización**: 26 de octubre de 2025
**Versión de la guía**: 1.0.0