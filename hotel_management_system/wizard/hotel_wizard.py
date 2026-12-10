from odoo import fields,models
class HotelWizard(models.TransientModel):
   _name = 'hotel.wizard'

   name = fields.Char()
   food_item_id = fields.Many2one('food.item', default=lambda self: self.env.context.get('active_id'))
   food_image = fields.Image(related='food_item_id.food_image')
   quantity_needed = fields.Integer()
   company_id = fields.Many2one(
       comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
   )


   def add_to_list_action(self):
      self.env['food.list'].create({
           'food_order_id': self.env.context.get('food_order_id'),
           'food_quantity': self.quantity_needed,
           'food_item_id': self.env.context.get('food_item_id'),
         })



