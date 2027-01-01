from odoo import api, fields, models
class ProductTemplate(models.Model):
    _inherit = "product.template"

    product_owner = fields.Many2one('res.partner', string="Product Owner")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )

    @api.model
    def _load_pos_data_fields(self,config_id):
        fields = super()._load_pos_data_fields(config_id)
        fields.append('product_owner')
        return fields

class PosOrderLine(models.Model):
    _inherit = "pos.order.line"
    product_owner=fields.Many2one(related='product_id.product_tmpl_id.product_owner',readonly=True)
    @api.model
    def _load_pos_data_fields(self,config_id):
        fields = super()._load_pos_data_fields(config_id)
        fields.append('product_owner')
        return fields


