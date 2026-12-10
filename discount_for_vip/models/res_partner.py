from odoo import fields, models, api
class ResPartner(models.Model):
    _inherit = "res.partner"

    is_vip = fields.Boolean(string="Is VIP")
    vip_discount = fields.Float(string="VIP Discount")
    enable_vip = fields.Boolean(string="Is VIP", compute="_compute_vip_is_vip")

    def _compute_vip_is_vip(self):
        self.enable_vip = False
        param = self.env['ir.config_parameter'].sudo()
        state = param.get_bool('testing_settings.enable_vip')
        print(state)
        if state:
            self.enable_vip = True






