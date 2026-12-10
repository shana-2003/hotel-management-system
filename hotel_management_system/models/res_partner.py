from odoo import fields, models
class ResPartner(models.Model):
    _inherit = "res.partner"

    is_hotel_guest = fields.Boolean(string="Hotel Guest")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )

