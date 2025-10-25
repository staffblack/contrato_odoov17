# Preguntas Frecuentes (FAQ) - Módulo de Contratos para Odoo v17

## Índice

1. [Preguntas Generales](#preguntas-generales)
2. [Instalación y Configuración](#instalación-y-configuración)
3. [Funcionalidades](#funcionalidades)
4. [Gestión de Contratos](#gestión-de-contratos)
5. [Servicios y Anexos](#servicios-y-anexos)
6. [Integración](#integración)
7. [Reportes y Análisis](#reportes-y-análisis)
8. [Multiempresa](#multiempresa)
9. [Casos de Uso](#casos-de-uso)
10. [Solución de Problemas](#solución-de-problemas)

## Preguntas Generales

### ¿Qué es el módulo de Contratos para Odoo v17?

Es un módulo completo de gestión de contratos de servicios profesionales que permite:
- Crear y gestionar contratos de servicios
- Definir servicios detallados y especificaciones
- Gestionar anexos y documentos
- Integrar con órdenes de venta y facturación
- Seguimiento completo del ciclo de vida del contrato
- Portal de cliente para acceso externo

### ¿Qué versiones de Odoo son compatibles?

**Versión soportada:**
- Odoo v17.0 (única versión soportada)

**Versiones NO compatibles:**
- Odoo v16.0 o anteriores
- Odoo v18.0 o posteriores (hasta su lanzamiento oficial)

### ¿Cuáles son los requisitos mínimos?

**Sistema:**
- RAM: 4GB mínimo, 8GB recomendado
- Espacio en disco: 2GB libres
- Python: 3.8 o superior
- PostgreSQL: 12 o superior

**Dependencias:**
- Módulos base: sale, account, mail, portal
- Python: python-docx>=0.8.11, reportlab>=3.6.0

### ¿El módulo soporta múltiples idiomas?

**Idiomas incluidos:**
- Español (idioma principal)
- Inglés (traducción parcial)

**Configuración:**
```
Configuración > Idiomas e Localización > Idiomas
```

**Para agregar nuevos idiomas:**
1. Instalar idioma en Odoo
2. Traducir strings en el módulo
3. Actualizar base de datos

### ¿Hay límites en la cantidad de contratos?

**Límites técnicos:**
- Base de datos: Sin límite práctico
- Archivo: Dependiente del espacio en disco
- Performance: Recomendado < 10,000 contratos activos

**Recomendaciones:**
- Archivar contratos completados antiguos
- Mantener contratos activos organizados
- Usar filtros para optimizar rendimiento

## Instalación y Configuración

### ¿Cómo instalar el módulo?

**Pasos básicos:**
1. Descargar archivos del módulo
2. Copiar a directorio addons de Odoo
3. Reiniciar Odoo
4. Actualizar lista de aplicaciones
5. Instalar desde Apps
6. Configurar empresa y dependencias

**¿Necesito conocimientos técnicos?**
- **Básico**: Sí, conocimiento de Odoo
- **Intermedio**: No, pero útil para personalización
- **Avanzado**: Solo para desarrollos específicos

### ¿El módulo requiere configuración inicial?

**Configuraciones obligatorias:**
- ✅ Datos de empresa completos
- ✅ RUC y representante legal
- ✅ Cuentas bancarias
- ✅ Productos de servicios
- ✅ Impuestos configurados

**Configuraciones opcionales:**
- Términos de pago personalizados
- Plantillas de documentos
- Grupos de usuarios
- Notificaciones automáticas

### ¿Puedo probar el módulo antes de implementar?

**Demo disponible:**
- Base de datos de demostración
- Contratos de ejemplo
- Datos de prueba incluidos

**¿Dónde encontrar la demo?**
```
Apps > Instalar Demo Data
```

**Datos de prueba incluyen:**
- 10 contratos de ejemplo
- 25 servicios configurados
- 15 anexos de muestra
- 5 clientes demo

### ¿Es compatible con Odoo.sh?

**Sí, compatible con:**
- Odoo.sh Enterprise
- Odoo.sh Community
- Cloud hosting compatible

**Consideraciones:**
- Verificar límites de memoria
- Configurar cron jobs
- Backup automático disponible

## Funcionalidades

### ¿Qué estados puede tener un contrato?

**Estados disponibles:**
1. **Borrador**: Contrato en creación
2. **Enviado**: Enviado al cliente
3. **Confirmado**: Confirmado por cliente
4. **En Progreso**: Servicios ejecutándose
5. **Completado**: Contrato finalizado
6. **Cancelado**: Contrato cancelado
7. **Expirado**: Contrato vencido

**¿Puedo cambiar el flujo de estados?**
Sí, modificando:
- Configuración > Técnico > Flujos de Trabajo
- Agregando transiciones personalizadas
- Configurando condiciones

### ¿Puedo generar documentos automáticamente?

**Documentos generables:**
- ✅ Contrato en PDF
- ✅ Contrato en Word (DOCX)
- ✅ Reportes personalizados
- ✅ Documentos de anexos
- ✅ Facturas desde contrato

**¿Qué necesito para generar Word?**
```bash
pip install python-docx==0.8.11
```

**¿Puedo personalizar las plantillas?**
Sí, editando:
- Reportes > Plantillas QWeb
- Configurando logos y formatos
- Modificando contenido

### ¿Hay control de versiones para anexos?

**Sí, incluye:**
- Versionado automático
- Historial de cambios
- Aprobación de versiones
- Comparación entre versiones

**¿Cómo funciona?**
```
Anexo > Historial de Versiones
├── Versión 1.0 - 25/10/2025
├── Versión 1.1 - 26/10/2025
└── Versión 2.0 - 27/10/2025
```

### ¿Puedo configurar notificaciones automáticas?

**Notificaciones disponibles:**
- ✅ Email al cambiar estados
- ✅ Recordatorios de vencimiento
- ✅ Alertas de servicios retrasados
- ✅ Notificaciones de anexos
- ✅ Resúmenes periódicos

**¿Cómo configurar?**
```
Configuración > Correo > Plantillas de Email
Contratos > Configuración > Notificaciones
```

## Gestión de Contratos

### ¿Puedo duplicar un contrato?

**Sí, opciones disponibles:**
- **Duplicar completo**: Todo el contrato
- **Duplicar servicios**: Solo servicios
- **Duplicar estructura**: Sin datos específicos

**Pasos:**
```
Contrato > Acciones > Duplicar
```

**¿Qué se copia?**
- Servicios y cantidades
- Anexos (sin archivos)
- Configuraciones
- No se copian fechas ni cliente

### ¿Cómo manejan los descuentos?

**Tipos de descuento:**
- Porcentaje por servicio
- Monto fijo por servicio
- Descuento global del contrato
- Descuento por volumen

**¿Dónde configurar?**
```
Servicio > Precio > Descuento
Contrato > Configuración > Descuento Global
```

### ¿Puedo tener contratos con fecha indefinida?

**Sí, configurar:**
```
Fecha Fin: [Dejar vacío]
Duración: [Se calcula desde inicio]
Estado: [Requiere renovación manual]
```

**Consideraciones:**
- No se marcan como expirados automáticamente
- Requiere monitoreo manual
- Recomendado para servicios recurrentes

### ¿Cómo se manejan las renovaciones?

**Proceso de renovación:**
1. Contrato próximo a vencer
2. Notificación automática
3. Duplicar contrato existente
4. Actualizar fechas y precios
5. Proceso de aprobación

**¿Es automático?**
- Parcialmente: notificación y duplicación
- Manual: actualización de datos y aprobación

## Servicios y Anexos

### ¿Qué tipos de servicios puedo gestionar?

**Tipos de servicios:**
- Asesoría académica
- Consultoría profesional
- Servicios educativos
- Capacitación técnica
- Desarrollo de proyectos

**¿Puedo crear tipos personalizados?**
Sí, configurando:
```
Ventas > Configuración > Productos > Categorías
```

### ¿Puedo gestionar servicios recurrentes?

**Sí, opciones:**
- Servicios con fecha de inicio y fin
- Servicios por horas/acceso
- Servicios con entregas parciales
- Servicios con renovaciones automáticas

**¿Cómo configurar?**
```
Servicio > Tipo de Servicio: [Recurrente]
Frecuencia: [Mensual/Trimestral/Anual]
```

### ¿Qué tipos de anexos son compatibles?

**Formatos soportados:**
- PDF, DOC, DOCX
- XLS, XLSX
- JPG, PNG, GIF
- TXT, RTF
- ZIP, RAR

**¿Hay límite de tamaño?**
- Por defecto: 50MB por archivo
- Configurable en:
```
Configuración > Parámetros del Sistema
ir_attachment.max_file_size = 52428800
```

### ¿Puedo vincular documentos externos?

**Sí, opciones:**
- URLs externas (Google Drive, SharePoint)
- Enlaces a repositorios
- Documentos en la nube
- APIs de terceros

## Integración

### ¿Se integra con el módulo de Ventas?

**Integración completa:**
- ✅ Creación automática de órdenes de venta
- ✅ Sincronización de líneas de pedido
- ✅ Facturación desde contrato
- ✅ Seguimiento de pagos

**¿Cómo activar?**
```
Configuración > Ventas > Configuración > Automatizaciones
☑ Crear orden de venta desde contrato
```

### ¿Funciona con el portal de clientes?

**Portal de cliente incluido:**
- Ver contratos propios
- Descargar documentos
- Recibir notificaciones
- Hacer seguimiento de pagos

**¿Los clientes pueden aprobar contratos?**
Sí, configurando:
```
Contrato > Configuración > Aprobación Cliente
☑ Permitir aprobación por portal
```

### ¿Se integra con contabilidad?

**Integración contable:**
- ✅ Generación automática de facturas
- ✅ Cuentas por cobrar
- ✅ Conciliación de pagos
- ✅ Reportes financieros

### ¿Puedo integrar con sistemas externos?

**APIs disponibles:**
- REST API para contratos
- Webhooks para eventos
- Importación/exportación CSV
- Conectores personalizados

## Reportes y Análisis

### ¿Qué reportes están disponibles?

**Reportes incluidos:**
- Contratos por estado
- Análisis de servicios
- Contratos por cliente
- Reportes financieros
- Análisis de rendimiento

**¿Puedo crear reportes personalizados?**
Sí, usando:
- Vista Pivote
- Vista Gráfico
- Filtros avanzados
- Exportación personalizada

### ¿Puedo exportar datos?

**Formatos de exportación:**
- ✅ Excel (.xlsx)
- ✅ CSV (.csv)
- ✅ PDF (.pdf)
- ✅ XML (.xml)

**¿Qué datos puedo exportar?**
- Lista de contratos
- Servicios por contrato
- Anexos y documentos
- Historial de cambios

### ¿Hay dashboard ejecutivo?

**Dashboard incluido:**
- Métricas clave (KPIs)
- Gráficos de tendencias
- Alertas automáticas
- Vista consolidada

**¿Puedo personalizar el dashboard?**
Sí, configurando:
- Widgets disponibles
- Período de análisis
- Filtros por defecto
- Colores y branding

## Multiempresa

### ¿El módulo soporta múltiples empresas?

**Sí, configuración completa:**
- Contratos por empresa
- Secuencias independientes
- Reportes consolidados
- Permisos por empresa

**¿Cómo configurar?**
```
Configuración > Empresas > Crear Empresas
Configurar reglas de acceso
```

### ¿Puedo tener servicios compartidos?

**Sí, opciones:**
- Catálogo centralizado
- Precios por empresa
- Políticas corporativas
- Flexibilidad local

### ¿Los reportes pueden ser consolidados?

**Sí, reportes disponibles:**
- Consolidado por empresa
- Análisis comparativo
- KPIs globales
- Métricas unificadas

## Casos de Uso

### Caso 1: Empresa de Consultoría Académica

**Escenario:**
- Servicios de asesoría a universidades
- Proyectos de investigación
- Capacitaciones académicas
- Múltiples clientes educativos

**Configuración recomendada:**
```
Empresa: Universidad Partner S.A.
Servicios:
- Asesoría Metodológica: $1,500/proyecto
- Capacitación Docente: $800/curso
- Investigación Aplicada: $3,000/proyecto
```

**Flujo típico:**
1. Propuesta académica
2. Contrato por proyecto
3. Servicios diferenciados
4. Entregas académicas
5. Reporte de investigación

### Caso 2: Consultora de Servicios Profesionales

**Escenario:**
- Múltiples consultores
- Proyectos corporativos
- Servicios especializados
- Facturación por horas

**Configuración:**
```
Empresa: Consultora ABC S.A.
Servicios:
- Consultoría Estratégica: $120/hora
- Análisis Organizacional: $2,500/día
- Capacitación Empresarial: $1,200/sesión
```

**Workflow:**
1. Evaluación inicial
2. Propuesta económica
3. Contrato marco
4. Servicios por demanda
5. Facturación periódica

### Caso 3: Empresa de Capacitación Corporativa

**Escenario:**
- Programas de capacitación
- Múltiples sedes
- Certificaciones
- Seguimiento de asistentes

**Configuración:**
```
Empresa: CapacitaCorp S.A.
Servicios:
- Curso Presencial: $350/participante
- Curso Virtual: $250/participante
- Certificación: $500/certificado
- Material Didáctico: $50/paquete
```

**Proceso:**
1. Programación de cursos
2. Contrato por programa
3. Registro de participantes
4. Ejecución de capacitación
5. Certificación y seguimiento

### Caso 4: Agencia de Desarrollo de Proyectos

**Escenario:**
- Proyectos de software
- Metodologías ágiles
- Entregas iterativas
- Facturación por hito

**Configuración:**
```
Empresa: DevSolutions S.A.
Servicios:
- Análisis de Requerimientos: $4,000
- Desarrollo Módulo: $8,000/módulo
- Testing y QA: $2,500/fase
- Implementación: $3,000/día
```

**Metodología:**
1. Análisis y diseño
2. Contrato por fases
3. Desarrollo iterativo
4. Testing y validación
5. Implementación y cierre

### Caso 5: Servicios de Asesoría Legal

**Escenario:**
- Servicios legales corporativos
- Múltiples especialidades
- Honorarios por consulta
- Servicios recurrentes

**Configuración:**
```
Empresa: Legal Advisors S.A.
Servicios:
- Consulta Legal: $200/hora
- Redacción de Contratos: $500/contrato
- Asesoría Corporativa: $2,000/mes
- Litigios: $5,000 + % éxito
```

**Gestión:**
1. Consulta inicial
2. Evaluación de caso
3. Propuesta de servicios
4. Contrato de asesoría
5. Seguimiento y facturación

### Caso 6: Empresa de Servicios Técnicos

**Escenario:**
- Instalaciones técnicas
- Mantenimiento especializado
- Soporte técnico
- Garantías de servicio

**Configuración:**
```
Empresa: TechServices S.A.
Servicios:
- Instalación Sistema: $1,200/instalación
- Mantenimiento Mensual: $200/mes
- Soporte Técnico: $80/hora
- Actualizaciones: $300/actualización
```

**Proceso:**
1. Evaluación técnica
2. Propuesta de servicios
3. Contrato de instalación
4. Mantenimiento preventivo
5. Soporte y actualizaciones

## Solución de Problemas

### Problemas Frecuentes

#### "No puedo ver el menú de Contratos"

**Posibles causas:**
- Módulo no instalado correctamente
- Usuario sin permisos
- Empresa no configurada

**Solución:**
```
1. Verificar instalación: Apps > Contratos V2
2. Asignar grupos: Configuración > Usuarios
3. Verificar empresa: Configuración > Empresas
```

#### "Error al calcular totales"

**Posibles causas:**
- Impuestos mal configurados
- Servicios sin precio
- Campos computados fallando

**Solución:**
```
1. Verificar impuestos: Contabilidad > Impuestos
2. Revisar servicios: Agregar precios
3. Recalcular: Editar y guardar contrato
```

#### "No puedo cambiar el estado del contrato"

**Posibles causas:**
- Permisos insuficientes
- Validaciones fallando
- Workflow mal configurado

**Solución:**
```
1. Verificar permisos: Configuración > Grupos
2. Revisar validaciones: Campos obligatorios
3. Recargar página: F5 o Ctrl+F5
```

#### "El PDF no se genera"

**Posibles causas:**
- Dependencias faltantes (wkhtmltopdf)
- Plantilla de reporte corrupta
- Permisos de archivo

**Solución:**
```bash
# Instalar wkhtmltopdf
sudo apt-get install wkhtmltopdf

# Verificar reporte
Configuración > Técnico > Reportes
```

#### "Las notificaciones no funcionan"

**Posibles causas:**
- Email no configurado
- Plantillas de email faltantes
- Servidor SMTP no configurado

**Solución:**
```
Configuración > Correo > Servidor SMTP
Configuración > Correo > Plantillas de Email
```

### Mejores Prácticas

#### Para Optimizar Rendimiento

**Recomendaciones:**
- Archivar contratos antiguos regularmente
- Usar filtros para reducir datos mostrados
- Configurar índices en campos críticos
- Monitorear uso de memoria

#### Para Evitar Errores

**Buenas prácticas:**
- Completar toda la información de empresa
- Verificar datos antes de confirmar contrato
- Hacer backup antes de cambios importantes
- Capacitar usuarios en el uso del módulo

#### Para Mantener Datos Limpios

**Rutinas recomendadas:**
- Revisar contratos borrador periódicamente
- Archivar contratos completados
- Limpiar anexos innecesarios
- Verificar integridad de datos mensualmente

### Preguntas Específicas de Soporte

#### ¿Puedo recuperar un contrato eliminado?

**Depende del estado:**
- **Con backup**: Restaurar desde backup
- **Base de datos**: Posible recuperación técnica
- **Archivado**: Se puede reactivar

#### ¿Cómo migrar datos desde otro sistema?

**Opciones disponibles:**
- Importación CSV
- API de integración
- Migración de base de datos
- Herramientas personalizadas

#### ¿Puedo personalizar los campos del contrato?

**Sí, opciones:**
- Campos calculados personalizados
- Campos adicionales vía técnico
- Desarrollo de módulos específicos
- Configuración de vistas

#### ¿El módulo cumple con regulaciones locales?

**Funcionalidades incluidas:**
- Campos para RUC y datos fiscales
- Soporte para diferentes monedas
- Cumplimiento fiscal configurable
- Reportes regulatorios

#### ¿Hay capacitación disponible?

**Opciones de capacitación:**
- Documentación completa incluida
- Videos tutoriales disponibles
- Capacitación presencial (bajo solicitud)
- Soporte técnico especializado

### Contacto y Soporte

#### ¿Dónde obtener ayuda?

**Canales disponibles:**
- Documentación técnica: Este FAQ
- Soporte técnico: soporte@empresa.com
- Comunidad de usuarios: Foro Odoo
- Consultoría especializada: Por solicitud

#### ¿Hay servicio de consultoría?

**Servicios disponibles:**
- Implementación personalizada
- Capacitación de usuarios
- Desarrollo de funcionalidades
- Integración con sistemas

#### ¿Cómo reportar bugs?

**Proceso de reporte:**
1. Documentar error detalladamente
2. Incluir logs y screenshots
3. Enviar a soporte técnico
4. Seguimiento del caso

### Información de Versión

#### Versión Actual

**Módulo:**
- Versión: 17.0.1.0.0
- Fecha: Octubre 2025
- Compatibilidad: Odoo v17.0

#### Próximas Actualizaciones

**Roadmap:**
- v17.0.2.0: Firmas digitales
- v17.0.3.0: Integraciones avanzadas
- v18.0.0: Soporte para Odoo v18

#### Soporte de Versiones

**Política de soporte:**
- Última versión: Soporte completo
- Versión -1: Soporte limitado
- Versiones anteriores: Sin soporte

---

**Fecha de última actualización**: 26 de octubre de 2025
**Versión del FAQ**: 1.0.0