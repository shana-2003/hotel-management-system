from odoo import fields, models, api, Command
class AccountMove(models.Model):
    _inherit = "account.move"
    related_sale_order_ids = fields.Many2many('sale.order', domain="[('partner_id','=',partner_id),('invoice_status','=','to invoice')]"
   ,string="Related Sales Orders")

    @api.onchange('related_sale_order_ids')
    def onchange_related_sale_order_ids(self):
        invoice_lines = [Command.clear()]
        sale_lines = self.env['sale.order.line'].search([('order_id', 'in', self.related_sale_order_ids.ids)])
        for line in sale_lines:
            invoice_lines.append(Command.create({
                'name':line.product_id.name,
                'quantity':line.qty_invoiced,
                'price_unit':line.price_unit,
                'tax_ids':line.tax_ids
            }))
        self.invoice_line_ids = invoice_lines
