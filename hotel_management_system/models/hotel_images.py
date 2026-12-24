from odoo import api, fields, models
class HotelImages(models.Model):
    _name = 'hotel.images'
    _description = 'Hotel Images'

    hotel_image = fields.Image(string='Hotel Image')
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )