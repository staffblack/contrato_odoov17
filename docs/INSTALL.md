# Manual de Instalación - Módulo de Contratos para Odoo v17

## Descripción General

Este manual proporciona una guía paso a paso para instalar y configurar el módulo de Gestión de Contratos de Servicios Profesionales en Odoo v17.

## Requisitos del Sistema

### Requisitos Mínimos

- **Odoo**: Versión 17.0
- **Sistema Operativo**: Linux (Ubuntu 20.04+), Windows 10+, macOS 12+
- **Python**: 3.8 o superior
- **PostgreSQL**: 12 o superior
- **RAM**: 4GB mínimo, 8GB recomendado
- **Espacio en Disco**: 2GB libres para instalación

### Dependencias de Módulos

El módulo requiere que estén instalados los siguientes módulos de Odoo:

- ✅ `base` (Módulo base de Odoo)
- ✅ `sale` (Gestión de ventas)
- ✅ `account` (Contabilidad)
- ✅ `mail` (Sistema de correo)
- ✅ `portal` (Portal web de clientes)
- ✅ `web` (Interfaz web)
- ✅ `uom` (Unidades de medida)
- ✅ `product` (Gestión de productos)

### Dependencias de Python

```bash
# Instalación de dependencias externas
pip install python-docx>=0.8.11
pip install reportlab>=3.6.0
```

## Preparación del Entorno

### 1. Backup del Sistema

**IMPORTANTE**: Antes de cualquier instalación, realice un respaldo completo del sistema:

```bash
# Backup de la base de datos
pg_dump nombre_base_datos > backup_$(date +%Y%m%d).sql

# Backup de archivos filestore
tar -czf filestore_backup_$(date +%Y%m%d).tar.gz /path/to/odoo/filestore/
```

### 2. Verificar Permisos

```bash
# Verificar permisos en directorio de addons
ls -la /path/to/odoo/addons/
```

El directorio debe tener permisos de lectura/escritura para el usuario que ejecuta Odoo.

## Instalación Paso a Paso

### Paso 1: Preparación de Archivos

1. **Descargar/Transferir el Módulo**
   ```bash
   # Crear directorio para el módulo
   mkdir -p /path/to/odoo/addons/contract/
   
   # Copiar archivos del módulo
   cp -r contract_module_files/* /path/to/odoo/addons/contract/
   ```

2. **Verificar Estructura de Archivos**
   ```bash
   ls -la /path/to/odoo/addons/contract/
   ```
   
   Debe mostrar:
   ```
   __init__.py
   __manifest__.py
   models/
   views/
   security/
   data/
   reports/
   wizards/
   static/
   ```

### Paso 2: Configurar Dependencias

1. **Instalar Dependencias de Python**
   ```bash
   # Como usuario que ejecuta Odoo
   pip3 install python-docx==0.8.11
   pip3 install reportlab==3.6.0
   ```

2. **Verificar Instalación**
   ```bash
   python3 -c "import docx; print('python-docx instalado correctamente')"
   python3 -c "import reportlab; print('reportlab instalado correctamente')"
   ```

### Paso 3: Reiniciar Odoo

```bash
# Detener Odoo
sudo systemctl stop odoo

# Reiniciar Odoo
sudo systemctl start odoo

# Verificar estado
sudo systemctl status odoo
```

### Paso 4: Actualizar Lista de Aplicaciones

1. **Acceder a Odoo**
   - Abrir navegador web
   - Ir a `http://tu_servidor:8069/web/login`
   - Iniciar sesión como administrador

2. **Actualizar Lista de Aplicaciones**
   - Ir a **Apps**
   - Hacer clic en **Actualizar Lista de Aplicaciones**
   - Esperar a que complete la actualización

### Paso 5: Instalar el Módulo

1. **Buscar el Módulo**
   - En el menú **Apps**, buscar "Contratos"
   - Localizar "Gestión de Contratos de Servicios Profesionales"

2. **Instalar**
   - Hacer clic en **Instalar**
   - Esperar a que complete la instalación

### Paso 6: Verificar Instalación

1. **Verificar Menús**
   - Debería aparecer el menú **Contratos V2** en la barra de aplicaciones
   - Verificar submenús: Todos los Contratos, Nuevo Contrato, Servicios, Anexos

2. **Verificar Modelos**
   - Ir a **Configuración > Técnico > Modelo**
   - Buscar modelos: `contract.contract`, `contract.servicio`, `contract.anexo`

## Configuración Post-Instalación

### 1. Configuración de Empresa

```bash
# Acceder a: Configuración > Empresas
# Campos obligatorios:
- Nombre de la empresa
- RUC/ID Fiscal
- Representante Legal
- Dirección completa
- Teléfono y email
```

### 2. Configuración de Secuencias

El módulo crea automáticamente las secuencias necesarias. Verificar:

- **Configuración > Técnico > Secuencias e Identificadores**
- Buscar secuencia "Contratos" con código `contract.contract`

### 3. Configuración de Productos

1. **Crear Productos de Servicio**
   - Ir a **Ventas > Productos**
   - Crear productos con tipo "Servicio"
   - Configurar precio y unidad de medida

2. **Configurar Impuestos**
   - Ir a **Contabilidad > Configuración > Impuestos**
   - Crear impuesto IVA 12% (Ecuador) o según país

### 4. Configuración de Términos de Pago

El módulo crea automáticamente términos básicos. Verificar en:
- **Contabilidad > Configuración > Términos de Pago**

Términos creados:
- "50% al firmar, 50% al entregar"
- "Pago completo al contratar"

### 5. Configuración de Cuentas Bancarias

```bash
# Configurar cuentas bancarias en:
# Configuración > Empresas > Cuentas Bancarias
```

## Configuración Avanzada

### 1. Configuración de Correo Electrónico

```bash
# Ir a Configuración > General > Configuración de Correo
# Configurar:
- Servidor SMTP
- Credenciales de envío
- Plantillas de correo
```

### 2. Configuración de Plantillas de Documentos

```bash
# Configurar plantillas en:
# Contratos V2 > Configuración > Plantillas
```

### 3. Configuración de Grupos de Seguridad

El módulo incluye grupos de seguridad que se crean automáticamente:

- **Contratos Usuario**: Acceso básico a contratos
- **Contratos Manager**: Acceso completo y configuración
- **Contratos Cliente**: Solo lectura desde portal

### 4. Configuración de Reportes

```bash
# Verificar reportes en:
# Contratos V2 > Reportes
```

## Verificación Final

### Checklist de Instalación

- [ ] Odoo v17 instalado y funcionando
- [ ] Módulo instalado sin errores
- [ ] Menús de Contratos V2 visibles
- [ ] Secuencias de contratos creadas
- [ ] Grupos de seguridad configurados
- [ ] Datos de empresa completos
- [ ] Productos de servicio creados
- [ ] Impuestos configurados
- [ ] Términos de pago disponibles
- [ ] Servidor de correo configurado
- [ ] Plantillas de documento configuradas

### Prueba Rápida

1. **Crear Contrato de Prueba**
   - Ir a **Contratos V2 > Nuevo Contrato**
   - Completar campos básicos
   - Agregar un servicio
   - Guardar contrato

2. **Verificar Cálculos**
   - Verificar subtotales e impuestos
   - Verificar totales
   - Verificar estados

3. **Probar Flujo de Estados**
   - Enviar contrato
   - Confirmar contrato
   - Marcar como en progreso
   - Completar contrato

## Solución de Problemas Comunes

### Error: "Módulo no encontrado"

**Causa**: Archivos del módulo no copiados correctamente

**Solución**:
```bash
# Verificar estructura de archivos
ls -la /path/to/odoo/addons/contract/

# Copiar archivos nuevamente si es necesario
cp -r contract_files/* /path/to/odoo/addons/contract/

# Reiniciar Odoo
sudo systemctl restart odoo
```

### Error: "Dependencia python-docx no encontrada"

**Causa**: Dependencia de Python no instalada

**Solución**:
```bash
# Instalar dependencia
pip3 install python-docx==0.8.11

# Verificar instalación
python3 -c "import docx; print('Instalado correctamente')"
```

### Error: "Secuencia no encontrada"

**Causa**: Secuencia no creada durante instalación

**Solución**:
- Ir a **Configuración > Técnico > Secuencias e Identificadores**
- Crear secuencia manualmente con código `contract.contract`

### Error: "Permisos insuficientes"

**Causa**: Odoo no puede escribir en directorio del módulo

**Solución**:
```bash
# Cambiar permisos
chown -R odoo:odoo /path/to/odoo/addons/contract/
chmod -R 755 /path/to/odoo/addons/contract/
```

### Error: "Menús no visibles"

**Causa**: Módulo no activado completamente

**Solución**:
1. Ir a **Configuración > Aplicaciones**
2. Buscar "Contratos"
3. Reinstalar o actualizar módulo

## Mantenimiento

### Actualizaciones

```bash
# Para actualizar el módulo:
1. Realizar backup
2. Copiar nuevos archivos
3. Reiniciar Odoo
4. Ir a Apps > Actualizar módulo
```

### Logs de Instalación

```bash
# Ver logs de Odoo durante instalación
tail -f /var/log/odoo/odoo.log
```

### Verificación de Integridad

```sql
-- Verificar integridad de datos en PostgreSQL
SELECT COUNT(*) FROM contract_contract;
SELECT COUNT(*) FROM contract_servicio;
SELECT COUNT(*) FROM contract_anexo;
```

## Soporte

### Información de Versión

- **Módulo**: Gestión de Contratos de Servicios Profesionales
- **Versión**: 17.0.1.0.0
- **Odoo**: v17
- **Licencia**: LGPL-3

### Contacto

Para soporte técnico:
- Revisar logs en `/var/log/odoo/`
- Verificar configuración según este manual
- Documentar errores con screenshots

### Archivos de Log Importantes

```bash
# Logs de Odoo
/var/log/odoo/odoo.log

# Logs del sistema
/var/log/syslog

# Logs de PostgreSQL
/var/log/postgresql/postgresql-*.log
```

---

**Fecha de última actualización**: 26 de octubre de 2025
**Versión del manual**: 1.0.0