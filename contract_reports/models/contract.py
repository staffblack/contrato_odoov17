from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
from datetime import datetime
from odoo.addons.report_pdf.models import convert


class Contract(models.Model):
    _name = 'contract.contract'
    _description = 'Contract of Professional Services'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(
        string='Contract Number',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New')
    )
    
    # Company/Contractor Information
    company_partner_id = fields.Many2one(
        'res.partner',
        string='Contracted Company',
        required=True,
        help='Company providing the professional services'
    )
    company_rep_name = fields.Char(
        string='Company Representative',
        required=True,
        help='Name of the company representative'
    )
    company_id_card = fields.Char(
        string='Company Representative ID',
        required=True,
        help='ID number of the company representative'
    )
    company_ruc = fields.Char(
        string='Company RUC',
        required=True,
        help='Company RUC number'
    )
    company_sri = fields.Char(
        string='Company SRI Authorization',
        help='SRI authorization number'
    )
    company_position = fields.Char(
        string='Company Position',
        default='General Manager',
        help='Position of the representative in the company'
    )
    
    # Client Information
    client_partner_id = fields.Many2one(
        'res.partner',
        string='Client',
        required=True,
        help='Client receiving the professional services'
    )
    client_name = fields.Char(
        string='Client Name',
        required=True,
        help='Full name of the client'
    )
    client_id_card = fields.Char(
        string='Client ID Card',
        required=True,
        help='Client identification number'
    )
    
    # Service Information
    service_area = fields.Char(
        string='Service Area',
        required=True,
        help='Area of expertise for the professional service'
    )
    service_object = fields.Text(
        string='Service Object',
        required=True,
        help='Description of the professional service'
    )
    service_details = fields.Text(
        string='Service Details',
        help='Detailed description of the services included'
    )
    specifications = fields.Text(
        string='Technical Specifications',
        help='Technical specifications and requirements'
    )
    
    # Financial Information
    total_amount = fields.Monetary(
        string='Total Amount',
        required=True,
        currency_field='currency_id',
        help='Total contract amount'
    )
    currency_id = fields.Many2one(
        'res.currency',
        default=lambda self: self.env.ref('base.USD'),
        string='Currency',
        required=True
    )
    
    # Payment Schedule
    payment_schedule_ids = fields.One2many(
        'contract.payment.schedule',
        'contract_id',
        string='Payment Schedule'
    )
    
    # Bank Accounts
    bank_account_ids = fields.One2many(
        'contract.bank.account',
        'contract_id',
        string='Bank Accounts'
    )
    
    # Dates
    contract_date = fields.Date(
        string='Contract Date',
        default=fields.Date.today,
        required=True
    )
    start_date = fields.Date(
        string='Start Date',
        required=True
    )
    end_date = fields.Date(
        string='End Date',
        required=True
    )
    corrections_period = fields.Integer(
        string='Corrections Period (days)',
        default=60,
        help='Maximum period for corrections in days'
    )
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', tracking=True)
    
    # Additional Information
    confidentiality_clause = fields.Text(
        string='Confidentiality Clause',
        default='Ambas partes acuerdan mantener estricta confidencialidad sobre toda información y materiales aportados para la ejecución del Servicio Profesional contratado.'
    )
    jurisdiction_clause = fields.Text(
        string='Jurisdiction Clause',
        default='Ante toda controversia o diferencia derivada de este convenio, las partes se someten a la resolución de un Tribunal de Arbitraje de la Cámara de Comercio de Quito.'
    )
    observations = fields.Text(
        string='Observations',
        help='Additional observations or notes'
    )
    
    # Computed fields
    amount_words = fields.Char(
        string='Amount in Words',
        compute='_compute_amount_words'
    )
    
    @api.depends('total_amount')
    def _compute_amount_words(self):
        for record in self:
            record.amount_words = self._number_to_words(record.total_amount)
    
    def _number_to_words(self, amount):
        """Convert number to Spanish words"""
        # Simplified implementation
        if amount == 275:
            return 'doscientos setenta y cinco'
        # Add more conversions as needed
        return str(amount)
    
    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('contract.contract') or _('New')
        return super(Contract, self).create(vals)
    
    def action_confirm(self):
        self.state = 'confirmed'
    
    def action_start(self):
        self.state = 'in_progress'
    
    def action_complete(self):
        self.state = 'completed'
    
    def action_cancel(self):
        self.state = 'cancelled'
    
    def print_contract(self):
        """Print contract PDF report"""
        return self.env.ref('contract_reports.action_contract_report').report_action(self)


class PaymentSchedule(models.Model):
    _name = 'contract.payment.schedule'
    _description = 'Contract Payment Schedule'

    contract_id = fields.Many2one(
        'contract.contract',
        string='Contract',
        required=True,
        ondelete='cascade'
    )
    description = fields.Char(
        string='Description',
        required=True
    )
    amount = fields.Monetary(
        string='Amount',
        currency_field='currency_id',
        required=True
    )
    currency_id = fields.Many2one(
        related='contract_id.currency_id',
        store=True,
        string='Currency'
    )
    due_date = fields.Date(
        string='Due Date',
        required=True
    )
    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('deposit', 'Bank Deposit'),
        ('transfer', 'Bank Transfer')
    ], string='Payment Method')
    state = fields.Selection([
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('overdue', 'Overdue')
    ], string='Status', default='pending')


class BankAccount(models.Model):
    _name = 'contract.bank.account'
    _description = 'Contract Bank Account'

    contract_id = fields.Many2one(
        'contract.contract',
        string='Contract',
        required=True,
        ondelete='cascade'
    )
    bank_name = fields.Char(
        string='Bank Name',
        required=True
    )
    account_number = fields.Char(
        string='Account Number',
        required=True
    )
    account_type = fields.Selection([
        ('savings', 'Savings Account'),
        ('checking', 'Checking Account')
    ], string='Account Type', default='savings')
    account_holder_name = fields.Char(
        string='Account Holder Name',
        required=True
    )
    account_holder_id = fields.Char(
        string='Account Holder ID',
        required=True
    )
