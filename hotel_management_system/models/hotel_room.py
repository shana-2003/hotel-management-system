from odoo import fields, models, api


class Room(models.Model):
    _name = "hotel.room"
    _description = "Hotel Room"
    _rec_name = "room_number"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    room_number = fields.Integer(string="Room Number")
    bed_type = fields.Selection([('single','Single'),('double','Double'),('dormitory','Dormitory')],string="Bed Type")
    available_beds = fields.Integer(string="Available Beds")
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    room_image = fields.Image(string="Room Image",store=True)
    night_rent = fields.Float(string="Night Rent",currency_field="currency_id")
    facility_ids = fields.Many2many('rooms.facilities', string="Facilities")
    state = fields.Selection([('available', 'Available'), ('not available', 'Not available')], string="State", default ="available")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )






