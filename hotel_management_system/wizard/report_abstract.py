from odoo import models,api
class HotelReportAbstract(models.AbstractModel):
    _name = 'report.hotel_management_system.report_hotel_accommodation'
    @api.model
    def _get_report_values(self, docids, data=None):
        return {
            'docs': data,
        }
