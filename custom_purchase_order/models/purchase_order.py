from odoo import  models, api, fields
class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    convert_to_date = fields.Date(compute='_compute_convert_to_date')

    def _compute_convert_to_date(self):
        for record in self:
            if record.date_planned:
                record.convert_to_date = record.date_planned.date()

    def schedule_activity(self):
        record = self.search([('receipt_status', '=', 'pending')])
        for rec in record:
            assigned_user_id = self.env.user.id
            if rec.convert_to_date < fields.Date.today():
                meeting = rec.activity_schedule('mail.mail_activity_data_call',
                                                   user_id=assigned_user_id,
                                                   summary = "Item not received yet")
        return meeting


















