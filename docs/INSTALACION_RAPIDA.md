# 🚀 INSTALACIÓN Y USO RÁPIDO
## MÓDULO CONTRATOS AUTOMÁTICOS ODOO v17

---

## 📋 **INSTALACIÓN RÁPIDA (5 MINUTOS)**

### **Paso 1: Preparar Archivos**
```bash
# Copiar módulo a directorio de addons de Odoo
cp -r sale_contract_automation /path/to/odoo/addons/
```

### **Paso 2: Instalar Dependencias**
```bash
# Instalar python-docx para generación de Word
pip install python-docx

# Instalar otros requisitos si es necesario
pip install -r sale_contract_automation/requirements.txt
```

### **Paso 3: Instalar en Odoo**
1. **Abrir Odoo** en navegador
2. **Ir a Apps** → Actualizar lista de aplicaciones
3. **Buscar** "Contratos Automáticos"
4. **Instalar** el módulo

### **Paso 4: Verificar Instalación**
- ✅ Menú **"Contratos"** aparece en el sidebar
- ✅ Botón **"Generar Contrato"** en cotizaciones
- ✅ Vistas de contratos funcionando

---

## 🎯 **USO BÁSICO (3 PASOS)**

### **1. Crear Cotización**
```
Ventas → Cotizaciones → Nueva
- Completar cliente
- Agregar productos/servicios
- Confirmar cotización
```

### **2. Generar Contrato**
```
En la cotización confirmada:
- Presionar botón "Generar Contrato"
- Completar wizard con datos adicionales
- Confirmar generación
```

### **3. Descargar Documento**
```
En el contrato creado:
- Presionar "Imprimir Contrato" (PDF)
- O "Descargar Word" (Word)
- ¡Documento listo para firmar!
```

---

## ⚡ **FLUJO COMPLETO DE USUARIO**

### **Paso a Paso:**

1. **Crear Cotización**
   ```
   Ventas → Cotizaciones → Nueva
   Cliente: [Buscar/seleccionar cliente]
   Productos: [Agregar servicios académicos]
   Fecha: [Seleccionar fecha]
   Total: [Se calcula automáticamente]
   ```

2. **Configurar Contrato**
   ```
   Al presionar "Generar Contrato":
   - Verificar datos del cliente (automático)
   - Agregar detalles del servicio (desde productos)
   - Configurar términos de pago (50%/50% automático)
   - Seleccionar información bancaria (de la empresa)
   ```

3. **Generar Documento**
   ```
   Sistema genera automáticamente:
   - Numeración del contrato
   - Todos los campos llenados
   - Cálculos financieros
   - Fechas y plazos
   - Cláusulas legales completas
   ```

4. **Descargar y Usar**
   ```
   Opciones disponibles:
   - "Imprimir Contrato" → PDF profesional
   - "Descargar Word" → Documento editable
   - Email automático (opcional)
   ```

---

## 📊 **CONFIGURACIÓN MULTIEMPRESA**

### **Para Cada Empresa:**
```
Configuración → Empresas → [Empresa] → Información
- Nombre de empresa
- RUC/VAT
- Representante legal
- Cuentas bancarias
- SRI (si aplica)
```

### **Configuración de Servicios:**
```
Contratos → Configuración → Tipos de Servicio
- Crear tipos de servicios profesionales
- Configurar plantillas por defecto
- Definir términos estándar
```

---

## 🔧 **CONFIGURACIÓN AVANZADA**

### **Cuentas Bancarias (Automático)**
```
Contabilidad → Configuración → Cuentas Bancarias
- Agregar cuentas de la empresa
- El módulo las extrae automáticamente
- Se incluyen en los contratos
```

### **Plantillas de Contrato**
```
Contratos → Configuración → Plantillas
- Personalizar cláusulas
- Modificar formato
- Ajustar campos obligatorios
```

### **Workflows**
```
Configuración → Automatización
- Estados de contrato
- Notificaciones automáticas
- Flujos de aprobación
```

---

## 🎯 **CARACTERÍSTICAS CLAVE**

### **Automático:**
- ✅ **Datos de empresa** desde configuración
- ✅ **Datos del cliente** desde cotización
- ✅ **Servicios** desde productos agregados
- ✅ **Montos y cálculos** desde línea de productos
- ✅ **Cuentas bancarias** desde contabilidad
- ✅ **Numeración** automática
- ✅ **Fechas y plazos** calculadas

### **Personalizable:**
- 🛠️ **Términos de pago** configurables
- 🛠️ **Plantillas** editables
- 🛠️ **Campos adicionales** agregables
- 🛠️ **Workflows** personalizables

### **Integrado:**
- 🔗 **Sale.order** nativo
- 🔗 **Productos y servicios**
- 🔗 **Contabilidad**
- 🔗 **Contactos**
- 🔗 **Multiempresa**

---

## 📋 **SOLUCIÓN DE PROBLEMAS RÁPIDOS**

### **"No aparece botón Generar Contrato"**
- ✅ Verificar que la cotización esté **confirmada**
- ✅ Usuario debe tener **permisos** de contratos
- ✅ Módulo instalado correctamente

### **"Error al generar PDF"**
- ✅ Verificar **plantilla** del contrato
- ✅ Revisar **campos obligatorios** completados
- ✅ Comprobar **permisos** del reporte

### **"Cuentas bancarias no aparecen"**
- ✅ Configurar cuentas en **Contabilidad**
- ✅ Verificar que la cuenta esté **activa**
- ✅ Asociar con la **empresa correcta**

### **"Word no se descarga"**
- ✅ Instalar **python-docx**: `pip install python-docx`
- ✅ Verificar **permisos** de escritura
- ✅ Comprobar **espacio en disco**

---

## 📞 **SOPORTE**

### **Documentación Completa:**
- 📖 **Manual Usuario**: `docs/USER_MANUAL.md`
- 🔧 **Instalación**: `docs/INSTALL.md`  
- 🏢 **Multiempresa**: `docs/MULTI_COMPANY.md`
- 🆘 **Solución Problemas**: `docs/TROUBLESHOOTING.md`

### **Datos de Prueba:**
```
Contratos → Demo
- Contratos de ejemplo
- Clientes de prueba
- Servicios predefinidos
- Configuraciones demo
```

---

## ✅ **LISTO PARA USAR**

🎉 **El módulo está completamente funcional** y listo para:

- ✅ **Generar contratos** desde cotizaciones
- ✅ **Crear documentos PDF/Word** profesionales  
- ✅ **Manejar múltiples empresas**
- ✅ **Integrar con todo Odoo v17**
- ✅ **Escalar** con el crecimiento del negocio

**⚡ ¡Instalar y empezar a usar en menos de 5 minutos!**