import json
from odoo import http
from odoo.http import request
class WebsiteFood(http.Controller):

    @http.route('/get_food_details', auth='public', type='http', website=True)
    def get_food_items(self, **kw):
        food_items = request.env['food.item'].sudo().search_read(
            [], fields=['food_image', 'name', 'price','description', 'id'])
        return request.render('hotel_management_system.food_items',{'food_details': food_items})

    @http.route('/get_food_orders', auth='public', type='http', website=True)
    def get_food_orders(self, **kw):
        food_orders = request.env['food.order'].sudo().search_read(
            [('guest_id', '=', self.env.user.partner_id.id)])
        return request.render('hotel_management_system.portal_my_food_orders',{'food_order': food_orders})




