# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class ContractServicio(models.Model):
    """Modelo para los servicios incluidos en un contrato"""
    _name = 'contract.servicio'
    _description = 'Servicio del Contrato'
    _order = 'sequence, id'
    _sql_constraints = [
        ('positive_quantity', 'CHECK(cantidad > 0)', 
         'La cantidad debe ser mayor que cero.'),
        ('positive_price', 'CHECK(precio >= 0)', 
         'El precio no puede ser negativo.'),
    ]

    # === INFORMACIÓN BÁSICA ===
    contract_id = fields.Many2one(
        'contract.contract',
        string='Contrato',
        ondelete='cascade',
        required=True,
        help='Contrato al que pertenece este servicio'
    )
    
    sequence = fields.Integer(
        string='Secuencia',
        default=10,
        help='Orden de visualización'
    )
    
    active = fields.Boolean(
        string='Activo',
        default=True,
        help='Permite ocultar el servicio sin eliminarlo'
    )
    
    # === DETALLES DEL SERVICIO ===
    name = fields.Char(
        string='Nombre del Servicio',
        required=True,
        help='Nombre descriptivo del servicio'
    )
    
    descripcion = fields.Text(
        string='Descripción',
        help='Descripción detallada del servicio'
    )
    
    product_id = fields.Many2one(
        'product.product',
        string='Producto/Servicio',
        domain=[('type', 'in', ['service', 'consu'])],
        help='Producto relacionado con el servicio'
    )
    
    category_id = fields.Many2one(
        'product.category',
        string='Categoría',
        help='Categoría del producto/servicio'
    )
    
    # === CANTIDADES Y PRECIOS ===
    uom_id = fields.Many2one(
        'uom.uom',
        string='Unidad de Medida',
        default=lambda self: self.env.ref('uom.product_uom_unit'),
        required=True,
        help='Unidad de medida del servicio'
    )
    
    cantidad = fields.Float(
        string='Cantidad',
        default=1.0,
        required=True,
        help='Cantidad del servicio'
    )
    
    precio = fields.Monetary(
        string='Precio Unitario',
        required=True,
        help='Precio unitario del servicio'
    )
    
    currency_id = fields.Many2one(
        'related',
        related='contract_id.currency_id',
        store=True,
        help='Moneda del servicio'
    )
    
    subtotal = fields.Monetary(
        string='Subtotal',
        compute='_compute_subtotal',
        store=True,
        help='Subtotal del servicio (cantidad × precio)'
    )
    
    # === IMPUESTOS ===
    tax_ids = fields.Many2many(
        'account.tax',
        string='Impuestos',
        domain=['|', ('active', '=', False), ('active', '=', True)],
        help='Impuestos aplicables al servicio'
    )
    
    tax_amount = fields.Monetary(
        string='Monto de Impuestos',
        compute='_compute_tax_amount',
        store=True,
        help='Monto total de impuestos'
    )
    
    total = fields.Monetary(
        string='Total',
        compute='_compute_total',
        store=True,
        help='Total del servicio (subtotal + impuestos)'
    )
    
    # === CARACTERÍSTICAS DEL SERVICIO ===
    tipo_servicio = fields.Selection([
        ('asesoria', 'Asesoría'),
        ('capacitacion', 'Capacitación'),
        ('consultoria', 'Consultoría'),
        ('desarrollo', 'Desarrollo'),
        ('revision', 'Revisión'),
        ('correccion', 'Corrección'),
        ('publicacion', 'Publicación'),
        ('otro', 'Otro'),
    ], string='Tipo de Servicio', default='asesoria')
    
    modalidad = fields.Selection([
        ('presencial', 'Presencial'),
        ('virtual', 'Virtual'),
        ('hibrida', 'Híbrida'),
        ('documento', 'Solo Documento'),
    ], string='Modalidad', default='virtual')
    
    # === PLAZOS Y ENTREGA ===
    fecha_entrega = fields.Date(
        string='Fecha de Entrega',
        help='Fecha estimada de entrega'
    )
    
    dias_duracion = fields.Integer(
        string='Días de Duración',
        help='Días estimados para completar el servicio'
    )
    
    horas_estimadas = fields.Float(
        string='Horas Estimadas',
        help='Horas estimadas para completar el servicio'
    )
    
    # === INCLUSIÓN/EXCLUSIÓN ===
    incluye = fields.Text(
        string='Incluye',
        help='Qué incluye este servicio'
    )
    
    no_incluye = fields.Text(
        string='No Incluye',
        help='Qué no incluye este servicio'
    )
    
    limitaciones = fields.Text(
        string='Limitaciones',
        help='Limitaciones del servicio'
    )
    
    # === REVISIONES Y CORRECCIONES ===
    num_revisiones = fields.Integer(
        string='Número de Revisiones',
        default=1,
        help='Número de revisiones incluidas'
    )
    
    dias_revision = fields.Integer(
        string='Días para Revisión',
        default=7,
        help='Días máximos para realizar revisiones'
    )
    
    # === ESPECIFICACIONES TÉCNICAS ===
    especificaciones_ids = fields.One2many(
        'contract.servicio.especificacion',
        'servicio_id',
        string='Especificaciones Técnicas',
        help='Especificaciones técnicas del servicio'
    )
    
    # === MÉTODOS COMPUTADOS =====================================================
    
    @api.depends('cantidad', 'precio')
    def _compute_subtotal(self):
        """Calcula el subtotal del servicio"""
        for servicio in self:
            servicio.subtotal = servicio.cantidad * servicio.precio
    
    @api.depends('subtotal', 'tax_ids')
    def _compute_tax_amount(self):
        """Calcula el monto de impuestos"""
        for servicio in self:
            total_tax = 0.0
            for tax in servicio.tax_ids:
                if tax.amount_type == 'percent':
                    total_tax += servicio.subtotal * (tax.amount / 100.0)
                elif tax.amount_type == 'fixed':
                    total_tax += tax.amount * servicio.cantidad
            servicio.tax_amount = total_tax
    
    @api.depends('subtotal', 'tax_amount')
    def _compute_total(self):
        """Calcula el total del servicio"""
        for servicio in self:
            servicio.total = servicio.subtotal + servicio.tax_amount
    
    # === MÉTODOS ONCHANGE =======================================================
    
    @api.onchange('product_id')
    def _onchange_product_id(self):
        """Actualiza campos basado en el producto seleccionado"""
        if self.product_id:
            self.name = self.product_id.name
            self.descripcion = self.product_id.description
            self.precio = self.product_id.list_price
            self.uom_id = self.product_id.uom_id
            self.category_id = self.product_id.categ_id
            self.tax_ids = self.product_id.taxes_id
    
    @api.onchange('cantidad', 'precio')
    def _onchange_cantidad_precio(self):
        """Validaciones al cambiar cantidad o precio"""
        if self.cantidad <= 0:
            raise ValidationError('La cantidad debe ser mayor que cero.')
        
        if self.precio < 0:
            raise ValidationError('El precio no puede ser negativo.')
    
    # === MÉTODOS DE VALIDACIÓN ==================================================
    
    @api.constrains('horas_estimadas')
    def _check_horas_estimadas(self):
        """Valida las horas estimadas"""
        for servicio in self:
            if servicio.horas_estimadas < 0:
                raise ValidationError('Las horas estimadas no pueden ser negativas.')
    
    @api.constrains('dias_duracion')
    def _check_dias_duracion(self):
        """Valida los días de duración"""
        for servicio in self:
            if servicio.dias_duracion < 0:
                raise ValidationError('Los días de duración no pueden ser negativos.')
    
    # === MÉTODOS DE ACCIÓN ======================================================
    
    def action_duplicate(self):
        """Duplica el servicio"""
        self.ensure_one()
        new_servicio = self.copy({
            'name': _('%s (Copia)') % self.name,
            'sequence': self.sequence + 1,
        })
        
        # Duplicar especificaciones
        for espec in self.especificaciones_ids:
            espec.copy({
                'servicio_id': new_servicio.id,
            })
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'contract.servicio',
            'res_id': new_servicio.id,
            'view_mode': 'form',
            'target': 'current',
        }
    
    def action_view_product(self):
        """Ver producto relacionado"""
        self.ensure_one()
        if not self.product_id:
            return False
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'product.product',
            'res_id': self.product_id.id,
            'view_mode': 'form',
            'target': 'current',
        }
    
    # === MÉTODOS AUXILIARES =====================================================
    
    def get_included_items_text(self):
        """Obtiene el texto de incluidos como lista"""
        if self.incluye:
            return [item.strip() for item in self.incluye.split('\n') if item.strip()]
        return []
    
    def get_excluded_items_text(self):
        """Obtiene el texto de no incluidos como lista"""
        if self.no_incluye:
            return [item.strip() for item in self.no_incluye.split('\n') if item.strip()]
        return []
    
    @api.model
    def get_default_taxes(self):
        """Obtiene los impuestos por defecto (12% IVA en Ecuador)"""
        return self.env['account.tax'].search([
            ('type_tax_use', '=', 'sale'),
            ('amount', '=', 12.0),
            ('active', '=', True)
        ])


class ContractServicioEspecificacion(models.Model):
    """Modelo para especificaciones técnicas de servicios"""
    _name = 'contract.servicio.especificacion'
    _description = 'Especificación Técnica del Servicio'
    _order = 'servicio_id, sequence, id'

    servicio_id = fields.Many2one(
        'contract.servicio',
        string='Servicio',
        ondelete='cascade',
        required=True,
        help='Servicio al que pertenece la especificación'
    )
    
    sequence = fields.Integer(
        string='Secuencia',
        default=10,
        help='Orden de visualización'
    )
    
    name = fields.Char(
        string='Especificación',
        required=True,
        help='Descripción de la especificación'
    )
    
    descripcion = fields.Text(
        string='Descripción',
        help='Descripción detallada de la especificación'
    )
    
    requerido = fields.Boolean(
        string='¿Requerido?',
        default=True,
        help='Indica si esta especificación es requerida'
    )
    
    cumplida = fields.Boolean(
        string='¿Cumplida?',
        default=False,
        help='Indica si esta especificación ha sido cumplida'
    )
    
    observaciones = fields.Text(
        string='Observaciones',
        help='Observaciones sobre la especificación'
    )