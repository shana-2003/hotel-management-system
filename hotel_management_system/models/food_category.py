from odoo import fields, models
class FoodCategory(models.Model):
    _name = 'food.category'
    _description = 'Food Category'
    _rec_name = 'category'

    category = fields.Char(string="category")
    name = fields.Many2one('food.item',string="Name")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )

