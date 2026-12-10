from odoo import models, fields
class ResConfigSettings(models.TransientModel):
   _inherit = 'res.config.settings'
   enable_vip = fields.Boolean(string="Enable VIP",
       config_parameter='testing_settings.enable_vip'
   )
