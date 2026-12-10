from odoo import fields,models
class RoomFacilities(models.Model):
    _name = 'rooms.facilities'
    _description = 'Room Facilities'
    _rec_name = 'facility_name'

    facility_name = fields.Char(string=" Facility Name")
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    price = fields.Monetary(currency_field="currency_id")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )
