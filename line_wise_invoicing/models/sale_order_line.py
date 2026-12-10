from odoo import fields, models, api, Command
from odoo.exceptions import UserError
class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'


    def action_create_invoice_button(self):
        invoice_lines = []
        print(self)
        if self.product_template_id.invoice_policy == 'delivery':
            if self.qty_delivered == 1:
                invoice_lines.append(
                    Command.create({
                        'name': self.product_id.name,
                        'quantity': self.product_uom_qty,
                        'price_unit': self.price_subtotal,
                        'sale_line_ids': [Command.link(self.id)],
                        'tax_ids': self.tax_ids,
                        # 'price_subtotal':self.amount_to_invoice_at_date
                    })
                )
                print(self.product_id.name)
                self.ensure_one()
            else:
                raise UserError("""You need to deliver the product""")
        if self.product_template_id.invoice_policy == 'order':
            invoice_lines.append(
                Command.create({
                    'name': self.product_id.name,
                    'quantity': self.product_uom_qty,
                    'price_unit': self.price_subtotal,
                    'sale_line_ids': [Command.link(self.id)],
                    'tax_ids': self.tax_ids,
                    # 'price_subtotal':self.amount_to_invoice_at_date
                })
            )
            print(self.product_id.name)
            self.ensure_one()

        invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.order_id.partner_id.id,
            'invoice_date': fields.Date.today(),
            'invoice_line_ids': invoice_lines,
        })



        return {
             'name' : 'Customer Invoice' ,
             'type' : 'ir.actions.act_window' ,
             'res_model' : 'account.move' ,
             'view_mode' : 'form' ,
             'res_id' : invoice.id ,
             'target' : 'current',
        }




