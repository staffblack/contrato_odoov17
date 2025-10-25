# Generador de Contratos Word para Odoo

## Descripción General

Este módulo para Odoo permite generar automáticamente contratos de prestación de servicios profesionales en formato Word (.docx) usando un wizard intuitivo y una plantilla personalizable.

## Características Principales

### ✨ Funcionalidades Core
- **Wizard Intuitivo**: Interfaz paso a paso para completar datos
- **Generación Automática**: Crea documentos Word profesionales
- **Plantilla Personalizable**: Usa plantilla estándar del Centro de Ayuda Académica
- **Validación en Tiempo Real**: Validación automática de datos
- **Cálculos Automáticos**: Calcula pagos y fechas automáticamente
- **Descarga Directa**: Descarga inmediata del documento generado

### 📋 Campos Soportados
- Datos del contratante (nombre, cédula, fechas)
- Objeto del contrato detallado
- Servicios contratados y especificaciones
- Información financiera (honorarios, anticipo, pago final)
- Vista previa antes de generar
- Información bancaria del contratado

### 🎨 Interfaz de Usuario
- Diseño responsive y moderno
- Notificaciones en tiempo real
- Contador de palabras en textareas
- Validación de cédula ecuatoriana
- Cálculos automáticos de pagos
- Interfaz móvil-friendly

## Instalación

### Prerrequisitos
- Odoo 15.0 o superior
- Python 3.8+
- Librería python-docx

### Pasos de Instalación

1. **Instalar dependencias de Python:**
   ```bash
   pip install python-docx
   ```

2. **Copiar módulo a Odoo:**
   ```bash
   cp -r contract_word /path/to/odoo/addons/
   ```

3. **Actualizar lista de aplicaciones:**
   - Ir a Apps → Actualizar lista de aplicaciones

4. **Instalar el módulo:**
   - Buscar "Generador de Contratos Word"
   - Hacer clic en Instalar

## Estructura del Módulo

```
contract_word/
├── __manifest__.py           # Manifiesto del módulo
├── wizards/
│   ├── __init__.py
│   ├── contract_wizard.py    # Lógica principal del wizard
│   └── contract_wizard_view.xml  # Vistas del wizard
├── static/
│   └── src/
│       ├── js/
│       │   └── contract_word.js  # JavaScript frontend
│       └── css/
│           └── contract_wizard.css # Estilos CSS
├── data/
│   └── ir_sequence_data.xml  # Secuencias y configuraciones
├── security/
│   └── ir.model.access.csv   # Permisos de seguridad
├── demo/
│   └── contract_demo.xml     # Datos de demostración
└── README.md
```

## Uso del Sistema

### 1. Acceder al Generador
- Menú: **Contratos → Generador de Contratos Word**
- O desde el dashboard principal

### 2. Completar Datos
El wizard tiene 4 pestañas principales:

#### Pestaña 1: Datos del Contratante
- **Nombre completo**: Campo obligatorio
- **Cédula de identidad**: Validación automática ecuatoriana
- **Fecha de inicio**: Por defecto fecha actual
- **Fecha de fin**: Calculada automáticamente (+30 días)

#### Pestaña 2: Servicios Contratados
- **Objeto del contrato**: Descripción detallada
- **Servicios contratados**: Especificaciones detalladas
- **Especificaciones técnicas**: Anexo adicional

#### Pestaña 3: Información Financiera
- **Honorarios totales**: Campo numérico
- **Anticipo**: 50% por defecto, calculable automáticamente
- **Pago final**: Calculado automáticamente
- **Información bancaria**: Datos precargados

#### Pestaña 4: Vista Previa
- Resumen de todos los datos
- Validación antes de generar
- Botón de generación directa

### 3. Generar Documento
- Hacer clic en "Generar Documento Word"
- Validación automática de datos
- Descarga automática del archivo

## Configuración Avanzada

### Secuencias Automáticas
```xml
<!-- Configuración de secuencia para contratos -->
<record id="sequence_contract_wizard" model="ir.sequence">
    <field name="name">Contract Wizard Sequence</field>
    <field name="code">contract.wizard</field>
    <field name="prefix">CONT-</field>
    <field name="suffix"></field>
    <field name="padding">6</field>
</record>
```

### Parámetros del Sistema
- `contract.default_honorarios`: Honorarios por defecto
- `contract.default_duration_days`: Duración por defecto
- `contract.auto_calculate_payments`: Cálculo automático
- `contract.require_validation`: Validación requerida

### Grupos y Permisos
- **Contract Manager**: Acceso completo
- **Contract User**: Acceso de solo lectura
- **Technical**: Acceso técnico completo

## Estructura del Documento Generado

El documento Word incluye:

### Encabezado
- Título del contrato
- Número de contrato único
- Fecha de generación

### Cláusulas del Contrato
1. **PRIMERA: COMPARECIENTES**
2. **SEGUNDA: ANTECEDENTES**
3. **TERCERA: OBJETO DEL CONTRATO**
4. **CUARTA: OBLIGACIONES DE LAS PARTES**
5. **QUINTA: PRECIO Y FORMA DE PAGO**
6. **SEXTA: DECLARACIONES**
7. **SÉPTIMA: CONFIDENCIALIDAD**
8. **OCTAVA: TIEMPO DE EJECUCIÓN**
9. **NOVENA: RATIFICACIÓN**
10. **DÉCIMA: JURISDICCIÓN**

### Anexos
- Especificaciones técnicas personalizadas
- Información adicional del contrato

### Firmas
- Espacio para firmas de ambas partes
- Datos de identificación completos

## Personalización

### Modificar Plantilla
Editar archivo: `wizards/contract_wizard.py`
```python
def _add_contract_content(self, doc):
    # Modificar contenido según necesidades
    self._add_clause(doc, 'TÍTULO', 'CONTENIDO')
```

### Agregar Campos
1. Definir campo en modelo Python
2. Agregar en vista XML
3. Incluir en JavaScript
4. Actualizar plantilla Word

### Estilos CSS
Modificar: `static/src/css/contract_wizard.css`
```css
/* Personalizar colores */
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
}
```

## API y Extensibilidad

### Métodos Principales
```python
# Generar documento
def generate_contract_docx(self):
    """Genera documento Word del contrato"""
    
# Configurar estilos
def _setup_styles(self, doc):
    """Configura estilos del documento"""
    
# Agregar contenido
def _add_contract_content(self, doc):
    """Agrega contenido principal del contrato"""
```

### Hooks para Personalización
```python
def _custom_clause(self, doc, data):
    """Hook para cláusulas personalizadas"""
    
def _additional_formatting(self, doc):
    """Hook para formato adicional"""
```

## Resolución de Problemas

### Errores Comunes

#### Error: "python-docx no encontrado"
```bash
pip install python-docx
```

#### Error: "Permisos insuficientes"
- Verificar grupo del usuario
- Revisar archivo `ir.model.access.csv`

#### Error: "Documento no se genera"
- Verificar permisos de escritura
- Revisar logs de Odoo
- Comprobar datos requeridos

### Validación de Datos
- Cédula ecuatoriana (10 dígitos)
- Fechas válidas y coherentes
- Montos numéricos positivos
- Campos obligatorios completados

### Logs y Debugging
```python
import logging
logger = logging.getLogger(__name__)

# Agregar logging personalizado
logger.info(f"Generando contrato para: {self.contratante_name}")
```

## Rendimiento y Optimización

### Mejores Prácticas
- Validar datos antes de generar
- Usar lazy loading para datos grandes
- Comprimir archivos generados
- Cachear plantillas frecuentes

### Límites Recomendados
- Textos máximos: 10,000 caracteres por campo
- Concurrentes: Máximo 10 usuarios simultáneos
- Documentos por día: Sin límite específico

## Seguridad

### Validación de Entrada
- Sanitización de todos los inputs
- Validación de tipos de datos
- Límites de longitud
- Escape de caracteres especiales

### Permisos
- Control granular por grupos
- Logs de auditoría
- Backup automático de documentos

## Soporte y Mantenimiento

### Contacto
- **Email**: ayudaacademicapersonalizada@gmail.com
- **Sitio Web**: https://www.centroayudaacademica.com
- **Soporte Técnico**: Disponible 24/7

### Actualizaciones
- Versiones semánticas
- Changelog detallado
- Migración automática de datos
- Notificaciones de actualización

### Contribuir
1. Fork del repositorio
2. Crear rama feature
3. Commit de cambios
4. Pull request
5. Revisión de código

## Licencia

Este módulo está licenciado bajo LGPL-3. Ver archivo LICENSE para más detalles.

## Changelog

### v15.0.1.0.0 (2025-10-26)
- Versión inicial
- Wizard completo de generación
- Integración con Odoo 15.0
- Soporte para español
- Validación de cédula ecuatoriana
- Documentación completa

## Roadmap

### Próximas Funcionalidades
- [ ] Soporte para PDF
- [ ] Firma digital
- [ ] Plantillas múltiples
- [ ] Integración con CRM
- [ ] API REST
- [ ] Multi-empresa
- [ ] Reportes avanzados
- [ ] Notificaciones automáticas

### Mejoras Planeadas
- Interfaz drag-and-drop
- Editor visual de plantillas
- Integración con calendario
- Historial de versiones
- Colaboración en tiempo real

---

**Desarrollado por**: Centro de Ayuda Académica Profesional  
**Versión**: 15.0.1.0.0  
**Última actualización**: 26 de octubre de 2025  
**Compatibilidad**: Odoo 15.0+