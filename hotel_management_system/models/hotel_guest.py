from odoo import fields,models
class HotelGuest(models.Model):
    _name = 'hotel.guest'
    _description = 'Hotel Guest'
    _rec_name = 'partner_id'

    partner_id = fields.Many2one('res.partner',string='Guest name')
    age = fields.Integer(string='Age')
    gender = fields.Selection([(
        'male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string="Gender")
    guest_detail_id = fields.Many2one('hotel.accommodation',string='Additional Guest')
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )