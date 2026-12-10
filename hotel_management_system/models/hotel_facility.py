from odoo import fields,models
class HotelFacilities(models.Model):
    _name = 'hotel.facilities'
    _description = 'Hotel Facilities'
    _rec_name = 'hotel_facility'

    hotel_facility = fields.Char(string=" Hotel Facilities")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )