import json
from odoo import http
from odoo.http import request
class WebsiteFood(http.Controller):

    @http.route('/get_food_details', auth='public', type='http', website=True)
    def get_food_items(self, **kw):
        print("jhff hotel_management_system.food_items")
        food_items = request.env['food.item'].sudo().search_read(
            [], fields=['food_image', 'name', 'price','description', 'id'])
        print(food_items)
        return request.render('hotel_management_system.food_items',{'food_details': food_items})





