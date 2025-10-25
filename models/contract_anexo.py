# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class ContractAnexo(models.Model):
    """Modelo para los anexos de contratos"""
    _name = 'contract.anexo'
    _description = 'Anexo de Contrato'
    _order = 'contract_id, sequence, id'
    _sql_constraints = [
        ('name_contract_unique', 
         'unique(name, contract_id)', 
         'El nombre del anexo debe ser único dentro del contrato.'),
    ]

    # === INFORMACIÓN BÁSICA ===
    contract_id = fields.Many2one(
        'contract.contract',
        string='Contrato',
        ondelete='cascade',
        required=True,
        help='Contrato al que pertenece este anexo'
    )
    
    sequence = fields.Integer(
        string='Secuencia',
        default=10,
        help='Orden de visualización'
    )
    
    active = fields.Boolean(
        string='Activo',
        default=True,
        help='Permite ocultar el anexo sin eliminarlo'
    )
    
    # === DETALLES DEL ANEXO ===
    name = fields.Char(
        string='Nombre del Anexo',
        required=True,
        help='Nombre descriptivo del anexo'
    )
    
    descripcion = fields.Text(
        string='Descripción',
        help='Descripción detallada del anexo'
    )
    
    tipo_anexo = fields.Selection([
        ('especificaciones', 'Especificaciones Técnicas'),
        ('cronograma', 'Cronograma'),
        ('presupuesto', 'Presupuesto Detallado'),
        ('metodologia', 'Metodología'),
        ('cv_especialista', 'CV del Especialista'),
        ('certificaciones', 'Certificaciones'),
        ('referencias', 'Referencias'),
        ('formatos', 'Formatos y Plantillas'),
        ('otro', 'Otro'),
    ], string='Tipo de Anexo', required=True)
    
    # === DOCUMENTOS ASOCIADOS ===
    attachment_ids = fields.Many2many(
        'ir.attachment',
        string='Documentos',
        help='Archivos asociados a este anexo'
    )
    
    document_url = fields.Char(
        string='URL del Documento',
        help='URL externa del documento (si aplica)'
    )
    
    # === CONTENIDO DEL ANEXO ===
    contenido_texto = fields.Html(
        string='Contenido',
        help='Contenido del anexo en formato HTML'
    )
    
    contenido_plantilla = fields.Boolean(
        string='¿Es Plantilla?',
        default=False,
        help='Indica si el contenido es una plantilla reutilizable'
    )
    
    # === VALIDACIÓN Y APROBACIÓN ===
    required = fields.Boolean(
        string='¿Requerido?',
        default=False,
        help='Indica si este anexo es requerido para el contrato'
    )
    
    approved = fields.Boolean(
        string='¿Aprobado?',
        default=False,
        help='Indica si este anexo ha sido aprobado'
    )
    
    approved_by = fields.Many2one(
        'res.users',
        string='Aprobado por',
        help='Usuario que aprobó el anexo'
    )
    
    approved_date = fields.Datetime(
        string='Fecha de Aprobación',
        help='Fecha en que fue aprobado el anexo'
    )
    
    approval_notes = fields.Text(
        string='Notas de Aprobación',
        help='Notas sobre la aprobación del anexo'
    )
    
    # === CONTROL DE VERSIONES ===
    version = fields.Char(
        string='Versión',
        default='1.0',
        help='Versión del anexo'
    )
    
    revision_notes = fields.Text(
        string='Notas de Revisión',
        help='Notas sobre los cambios en esta versión'
    )
    
    # === FECHAS IMPORTANTES ===
    fecha_creacion = fields.Datetime(
        string='Fecha de Creación',
        default=fields.Datetime.now,
        readonly=True,
        help='Fecha de creación del anexo'
    )
    
    fecha_entrega = fields.Date(
        string='Fecha de Entrega',
        help='Fecha estimada de entrega del anexo'
    )
    
    fecha_aprobacion = fields.Date(
        string='Fecha de Aprobación',
        help='Fecha de aprobación del anexo'
    )
    
    # === RESPONSABLE ===
    responsible_id = fields.Many2one(
        'res.users',
        string='Responsable',
        default=lambda self: self.env.user,
        help='Usuario responsable del anexo'
    )
    
    # === ESTADO ===
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('review', 'En Revisión'),
        ('approved', 'Aprobado'),
        ('rejected', 'Rechazado'),
        ('cancelled', 'Cancelado'),
    ], string='Estado', default='draft')
    
    # === CLASIFICACIÓN ===
    categoria = fields.Selection([
        ('legal', 'Legal'),
        ('tecnico', 'Técnico'),
        ('financiero', 'Financiero'),
        ('administrativo', 'Administrativo'),
        ('operativo', 'Operativo'),
    ], string='Categoría')
    
    nivel_confidencialidad = fields.Selection([
        ('publico', 'Público'),
        ('interno', 'Interno'),
        ('confidencial', 'Confidencial'),
        ('restringido', 'Restringido'),
    ], string='Nivel de Confidencialidad', default='interno')
    
    # === MÉTODOS COMPUTADOS =====================================================
    
    def _compute_attachment_count(self):
        """Cuenta los archivos adjuntos"""
        for anexo in self:
            anexo.attachment_count = len(anexo.attachment_ids)
    
    attachment_count = fields.Integer(
        string='Cantidad de Archivos',
        compute='_compute_attachment_count',
        help='Número de archivos adjuntos'
    )
    
    def _compute_is_overdue(self):
        """Verifica si el anexo está vencido"""
        for anexo in self:
            if anexo.fecha_entrega:
                anexo.is_overdue = anexo.fecha_entrega < fields.Date.today()
            else:
                anexo.is_overdue = False
    
    is_overdue = fields.Boolean(
        string='¿Vencido?',
        compute='_compute_is_overdue',
        help='Indica si el anexo está vencido'
    )
    
    # === MÉTODOS DE VALIDACIÓN ==================================================
    
    @api.constrains('fecha_aprobacion', 'fecha_entrega')
    def _check_fechas(self):
        """Valida coherencia en fechas"""
        for anexo in self:
            if anexo.fecha_aprobacion and anexo.fecha_entrega:
                if anexo.fecha_aprobacion < anexo.fecha_entrega:
                    raise ValidationError(
                        'La fecha de aprobación no puede ser anterior a la fecha de entrega.'
                    )
    
    # === MÉTODOS ONCHANGE =======================================================
    
    @api.onchange('tipo_anexo')
    def _onchange_tipo_anexo(self):
        """Actualiza contenido basado en el tipo de anexo"""
        if self.tipo_anexo and not self.descripcion:
            descriptions = {
                'especificaciones': 'Especificaciones técnicas detalladas del servicio',
                'cronograma': 'Cronograma de actividades y entregables',
                'presupuesto': 'Desglose detallado de costos',
                'metodologia': 'Metodología de trabajo propuesta',
                'cv_especialista': 'Currículum del especialista asignado',
                'certificaciones': 'Certificaciones y credenciales',
                'referencias': 'Referencias de trabajos anteriores',
                'formatos': 'Formatos y plantillas a utilizar',
                'otro': 'Documento adicional',
            }
            self.descripcion = descriptions.get(self.tipo_anexo, '')
    
    # === MÉTODOS DE ACCIÓN ======================================================
    
    def action_approve(self):
        """Aprueba el anexo"""
        self.ensure_one()
        if self.state == 'approved':
            return True
        
        self.state = 'approved'
        self.approved = True
        self.approved_by = self.env.user
        self.approved_date = fields.Datetime.now()
        self.fecha_aprobacion = fields.Date.today()
        
        return True
    
    def action_reject(self):
        """Rechaza el anexo"""
        self.ensure_one()
        self.state = 'rejected'
        self.approved = False
        self.approved_by = False
        self.approved_date = False
        self.fecha_aprobacion = False
        
        return True
    
    def action_send_for_review(self):
        """Envía el anexo para revisión"""
        self.ensure_one()
        if self.state not in ['draft', 'rejected']:
            raise ValidationError('Solo se pueden enviar para revisión anexos en borrador o rechazados.')
        
        self.state = 'review'
        return True
    
    def action_cancel(self):
        """Cancela el anexo"""
        self.ensure_one()
        if self.state == 'approved':
            raise ValidationError('No se pueden cancelar anexos ya aprobados.')
        
        self.state = 'cancelled'
        return True
    
    def action_duplicate(self):
        """Duplica el anexo"""
        self.ensure_one()
        new_anexo = self.copy({
            'name': _('%s (Copia)') % self.name,
            'sequence': self.sequence + 1,
            'state': 'draft',
            'approved': False,
            'approved_by': False,
            'approved_date': False,
            'fecha_aprobacion': False,
        })
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'contract.anexo',
            'res_id': new_anexo.id,
            'view_mode': 'form',
            'target': 'current',
        }
    
    def action_view_attachments(self):
        """Ver archivos adjuntos"""
        self.ensure_one()
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'ir.attachment',
            'view_mode': 'kanban,tree,form',
            'domain': [('id', 'in', self.attachment_ids.ids)],
            'name': 'Archivos Adjuntos',
            'context': {
                'default_res_model': self._name,
                'default_res_id': self.id,
            },
        }
    
    def action_download_template(self):
        """Descarga una plantilla del anexo"""
        self.ensure_one()
        
        if not self.contenido_plantilla:
            raise ValidationError('Este anexo no es una plantilla.')
        
        # Aquí se podría implementar la descarga de la plantilla
        # Por ahora, retornamos el contenido HTML
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'contract.anexo',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
        }
    
    # === MÉTODOS AUXILIARES =====================================================
    
    def get_template_content(self):
        """Obtiene el contenido como plantilla"""
        if self.contenido_plantilla:
            return self.contenido_texto
        return False
    
    def get_required_fields(self):
        """Obtiene los campos requeridos para el tipo de anexo"""
        if self.tipo_anexo:
            required_fields = {
                'especificaciones': ['name', 'contenido_texto'],
                'cronograma': ['name', 'contenido_texto'],
                'presupuesto': ['name', 'attachment_ids'],
                'metodologia': ['name', 'contenido_texto'],
                'cv_especialista': ['name', 'attachment_ids'],
                'certificaciones': ['name', 'attachment_ids'],
                'referencias': ['name', 'contenido_texto'],
                'formatos': ['name', 'attachment_ids'],
                'otro': ['name'],
            }
            return required_fields.get(self.tipo_anexo, ['name'])
        return ['name']
    
    def is_valid_for_contract(self):
        """Verifica si el anexo es válido para el contrato"""
        if not self.required:
            return True
        
        if self.required and not self.approved:
            return False
        
        return True
    
    @api.model
    def get_default_content_by_type(self, tipo_anexo):
        """Obtiene contenido por defecto basado en el tipo"""
        default_contents = {
            'especificaciones': '''
                <h3>ESPECIFICACIONES TÉCNICAS</h3>
                <p><strong>1. OBJETIVO</strong></p>
                <p>Descripción del objetivo del servicio...</p>
                
                <p><strong>2. ALCANCE</strong></p>
                <p>Descripción del alcance del trabajo...</p>
                
                <p><strong>3. METODOLOGÍA</strong></p>
                <p>Descripción de la metodología a utilizar...</p>
                
                <p><strong>4. ENTREGABLES</strong></p>
                <ul>
                    <li>Entregable 1</li>
                    <li>Entregable 2</li>
                </ul>
                
                <p><strong>5. CRITERIOS DE ACEPTACIÓN</strong></p>
                <p>Descripción de los criterios...</p>
            ''',
            
            'cronograma': '''
                <h3>CRONOGRAMA DE ACTIVIDADES</h3>
                <table class="table table-bordered">
                    <thead>
                        <tr>
                            <th>Actividad</th>
                            <th>Fecha Inicio</th>
                            <th>Fecha Fin</th>
                            <th>Entregable</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>Actividad 1</td>
                            <td></td>
                            <td></td>
                            <td></td>
                        </tr>
                    </tbody>
                </table>
            ''',
            
            'metodologia': '''
                <h3>METODOLOGÍA DE TRABAJO</h3>
                <p><strong>1. ENFOQUE</strong></p>
                <p>Descripción del enfoque metodológico...</p>
                
                <p><strong>2. FASES</strong></p>
                <p>Fase 1: Planificación<br>
                Fase 2: Ejecución<br>
                Fase 3: Entrega</p>
                
                <p><strong>3. HERRAMIENTAS</strong></p>
                <p>Lista de herramientas a utilizar...</p>
                
                <p><strong>4. CONTROL DE CALIDAD</strong></p>
                <p>Procedimientos de control de calidad...</p>
            ''',
        }
        
        return default_contents.get(tipo_anexo, '')
    
    def can_be_approved_by(self, user_id):
        """Verifica si un usuario puede aprobar este anexo"""
        # Por defecto, solo el responsable puede aprobar
        return self.responsible_id.id == user_id
    
    def get_status_color(self):
        """Obtiene el color para el estado"""
        colors = {
            'draft': 'secondary',
            'review': 'warning',
            'approved': 'success',
            'rejected': 'danger',
            'cancelled': 'dark',
        }
        return colors.get(self.state, 'secondary')