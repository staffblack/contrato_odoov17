import time
from odoo import api, models


class ContractReport(models.AbstractModel):
    _name = 'report.contract_reports.contract_report'
    _description = 'Contract Professional Services Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env['contract.contract'].browse(docids)
        
        return {
            'doc_ids': docids,
            'doc_model': 'contract.contract',
            'docs': docs,
            'time': time,
            'format_date': self._format_date,
            'format_currency': self._format_currency,
            'get_payment_total': self._get_payment_total,
        }

    def _format_date(self, date):
        """Format date to Spanish format"""
        if not date:
            return ''
        return date.strftime('%d/%m/%Y')

    def _format_currency(self, amount, currency):
        """Format currency amount"""
        if not amount:
            return '0.00'
        return f"{amount:,.2f} {currency}"

    def _get_payment_total(self, contract):
        """Get total paid amount from payment schedule"""
        total = 0.0
        for payment in contract.payment_schedule_ids:
            if payment.state == 'paid':
                total += payment.amount
        return total
