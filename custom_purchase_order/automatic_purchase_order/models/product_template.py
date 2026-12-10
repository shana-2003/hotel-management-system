from odoo import fields, models, api
class ProductTemplate(models.Model):
    _inherit = 'product.template'
    minimum_threshold = fields.Integer(string="Minimum Threshold",default=10)
    maximum_threshold = fields.Integer(string="Maximum Threshold",default=100)







