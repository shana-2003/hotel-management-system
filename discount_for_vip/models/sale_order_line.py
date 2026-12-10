from odoo import api, fields, models
class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    @api.onchange('product_id')
    def check_vip(self):
        if self.order_id.partner_id.is_vip and self.order_id.partner_id.enable_vip:
            discount_val = self.order_id.partner_id.vip_discount
            print(discount_val)
            self.discount = discount_val
        else:
            self.discount = 0.0

