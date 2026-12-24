from odoo import http
from odoo.http import request
class WebsiteImage(http.Controller):
    @http.route('/latest_hotel_images', auth='public',type='jsonrpc',  website=True)
    def get_hotel_images(self):
        hotel_images = request.env['hotel.images'].sudo().search_read(
            [], fields=[ 'hotel_image', 'id'])
        values = {
            'images': hotel_images,
        }
        return values
