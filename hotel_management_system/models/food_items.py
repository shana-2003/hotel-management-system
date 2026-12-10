from odoo import fields, models, api
class FoodItem(models.Model):
    _name = "food.item"
    _description = "Food Item"
    _rec_name = "name"

    name = fields.Char(required=True)
    food_image = fields.Image(store=True)
    category_id = fields.Many2one('food.category')
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    price = fields.Monetary(currency_field="currency_id")
    quantity = fields.Integer()
    description = fields.Char()
    food_order_id = fields.Many2one('food.order',string="Food Items")
    food_list_id = fields.Many2one('food.list',string="Food List")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )

    def action_order_food(self):
        """The function is used to pass all the details of the food order to hotel wizard model"""
        for rec in self:
            res = {
                'name': 'Order Food',
                'type': 'ir.actions.act_window',
                'view_mode': 'form',
                'res_model': 'hotel.wizard',
                'target': 'new',
                'context': {
                    'default_name': rec.name,
                    'food_item_id': rec.id,
                    'price' : rec.price,
                }
            }
            return res


    def create_product(self):
        """The function creates the food item to product model"""
        self.env['product.product'].create({
            'name': self.name,
            'list_price': self.price,
            'image_1920':self.food_image,
        })



