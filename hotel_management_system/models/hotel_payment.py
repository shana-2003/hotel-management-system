from odoo import models, fields
class HotelPayment(models.Model):
    _name = 'hotel.payment'
    _description = 'Hotel Payment'

    description = fields.Char(string="Description")
    quantity = fields.Integer(string="Quantity")
    units  = fields.Char(string="Units")
    order_reference = fields.Char(string="Order Reference")
    price = fields.Float(string="Price")
    UoM = fields.Char(string="Units")
    subtotal = fields.Float(string="Subtotal")
    total = fields.Integer(string="Total")
    hotel_accommodation_id = fields.Many2one('hotel.accommodation',string="Hotel Payment",ondelete='cascade')
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )

