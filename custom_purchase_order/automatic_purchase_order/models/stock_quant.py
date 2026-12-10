from odoo import fields, models, Command
class StockQuant(models.Model):
    _inherit = "stock.quant"

    def create_purchase_order(self):
        for quant in self:
            product = quant.product_id.product_tmpl_id
            if product.qty_available < product.minimum_threshold and product.seller_ids:
                vendor = product.seller_ids[0].partner_id
                quantity = product.maximum_threshold - product.qty_available
                if quantity > 0:
                    existing_order = self.env['purchase.order'].search([
                        ('partner_id', '=', vendor.id),
                        ('state', 'in', ['draft']) ], limit=1)
                    print(existing_order)
                    if existing_order:
                        existing_line = self.env['purchase.order.line'].search([
                            ('order_id', '=', existing_order.id),('product_id', '=', quant.product_id.id),
                        ])
                        if not existing_line:
                            existing_order.write({
                            'order_line':[
                            Command.create({
                            'order_id': existing_order.id,
                            'product_id': quant.product_id.id,
                            'name': quant.product_id.name,
                            'product_qty': quantity,
                            'price_unit': product.seller_ids.price or product.standard_price,
                            }) ]  })
                    else:
                        self.env['purchase.order'].create({
                            'partner_id': vendor.id,
                            'order_line': [
                                Command.create({
                                    'product_id': quant.product_id.id,
                                    'name': quant.product_id.name,
                                    'product_qty': quantity,
                                    'price_unit': product.seller_ids.price or product.standard_price,
                                })
                            ]
                        })


