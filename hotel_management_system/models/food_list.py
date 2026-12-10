from odoo import fields,models, api
class FoodList(models.Model):
    _name = 'food.list'
    _description = 'Food List'
    _rec_name = 'food_order_id'
    food_order_id = fields.Many2one('food.order',string='Booking Number')
    food_item_id = fields.Many2one('food.item',string='Food Name')
    hotel_acc_id = fields.Many2one('hotel.accommodation',string='Accommodation')
    food_description = fields.Char(related='food_item_id.description')
    food_image = fields.Image(string='Food Image')
    food_quantity = fields.Integer(string="Quantity")
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    food_price = fields.Monetary(related='food_item_id.price', string="Price")
    subtotal = fields.Integer(compute='_compute_subtotal', string="Subtotal")
    total = fields.Integer(string="Total")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )

    def _compute_subtotal(self):
        """This function is used to calculate the subtotal"""
        for record in self:
            record.subtotal = record.food_quantity * record.food_price





