# Módulo de Automatización de Contratos - Odoo v17

## Descripción

Este módulo proporciona una solución completa para la automatización de contratos de venta en Odoo v17. Permite gestionar contratos recurrentes con generación automática de facturas, notificaciones de renovación y seguimiento de renovaciones.

## Características Principales

### ✅ Gestión de Contratos Automatizados
- Creación y gestión de contratos recurrentes
- Automatización de facturación
- Seguimiento de fechas de renovación
- Gestión de plantillas de contrato

### ✅ Configuración Multiempresa
- Soporte completo para múltiples empresas
- Configuración de reglas por empresa
- Aislamiento de datos entre empresas

### ✅ Compatibilidad Community/Enterprise
- Funciona con Odoo Community Edition
- Compatible con Odoo Enterprise
- Dependencias opcionales para características Enterprise

### ✅ Automatización Avanzada
- Jobs programados para procesamiento automático
- Generación automática de facturas
- Notificaciones automáticas por email
- Renovaciones automáticas opcionales

### ✅ Portal de Cliente
- Acceso del cliente a sus contratos
- Visualización del estado de renovación
- Descarga de facturas generadas

## Instalación

1. Colocar el módulo en el directorio de addons de Odoo
2. Actualizar la lista de aplicaciones
3. Instalar el módulo desde Apps

## Dependencias

### Dependencias Principales
- `sale`: Gestión de ventas
- `sale_management`: Gestión avanzada de ventas
- `account`: Contabilidad y facturación
- `mail`: Sistema de mensajería
- `web`: Interfaz web

### Dependencias Opcionales
- `sale_enterprise`: Características Enterprise adicionales
- `account_enterprise`: Funcionalidades contables avanzadas

## Configuración

### 1. Configuración Básica
- Ir a `Automatización de Contratos > Configuración`
- Configurar opciones de automatización
- Establecer plantillas de notificación

### 2. Grupos de Usuario
- **Usuario Automatización Contratos**: Gestión básica
- **Manager Automatización Contratos**: Gestión completa
- **Admin Automatización Contratos**: Administración total

### 3. Configuración Multiempresa
- Las reglas se aplican por empresa automáticamente
- Configurar plantillas específicas por empresa
- Gestionar accesos según la empresa del usuario

## Uso

### Crear Contrato Automático
1. Ir a `Ventas > Contratos`
2. Hacer clic en "Nuevo"
3. Seleccionar plantilla (opcional)
4. Configurar fechas y frecuencia
5. Activar automatización si es necesario

### Gestión de Automatización
- Los contratos activos se procesan automáticamente
- Las facturas se generan según la frecuencia configurada
- Las notificaciones se envían automáticamente

## Cron Jobs

El módulo configura automáticamente los siguientes trabajos programados:

- **Procesamiento de Contratos**: Ejecuta la automatización diariamente
- **Generación de Facturas**: Genera facturas según la programación
- **Notificaciones de Renovación**: Envía recordatorios semanalmente
- **Limpieza de Registros**: Limpia registros antiguos mensualmente

## API

### Servicios REST Disponibles
- `/api/contracts`: Gestión de contratos
- `/api/invoices`: Gestión de facturas
- `/api/renewals`: Gestión de renovaciones

### XML-RPC
- Métodos disponibles en `contract.automation`
- Métodos disponibles en `contract.template`

## Seguridad

### Reglas de Acceso
- Contratos limitados por empresa
- Lectura de solo lectura para usuarios estándar
- Escritura solo para usuarios con permisos específicos

### Grupos de Seguridad
- `group_contract_automation_user`: Usuario básico
- `group_contract_automation_manager`: Manager
- `group_contract_automation_admin`: Administrador

## Soporte

Para soporte técnico y consultas:
- Crear issue en el repositorio
- Contactar al equipo de desarrollo
- Revisar documentación oficial

## Licencia

Este módulo está licenciado bajo LGPL-3.

## Versión

- **Versión**: 17.0.1.0.0
- **Odoo**: 17.x
- **Python**: 3.8+

## Changelog

### v17.0.1.0.0
- Versión inicial del módulo
- Gestión básica de contratos automatizados
- Configuración multiempresa
- Compatibilidad Community/Enterprise