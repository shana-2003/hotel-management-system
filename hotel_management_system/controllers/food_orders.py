from odoo import http
from odoo.http import request
from odoo import api, fields, models, tools
from odoo.http.stream import content_disposition
from odoo.tools import html_escape
from odoo import Command

class WebsiteOrderForm(http.Controller):

    @http.route('/website/foodorders/create', type='jsonrpc', auth='public', methods=['POST'], website=True, csrf=True)
    def create_booking(self, **post):
        """create a new food order when confirming button"""
        print("success",post)
        acc_details = request.env['hotel.accommodation'].sudo().search_read(
           domain=[
               ('guest_id', '=', self.env.user.partner_id.id),
                ('state','=','check-in'),
           ],
           fields=['booking_ref'],limit=1
        )
        print(acc_details)
        for item in acc_details:
            print(item['id'])
            acc_id = item['id']

        cart=post.get('cart')
        request.env['food.order'].sudo().create({
            'room_id':acc_id,
            'guest_id': self.env.user.partner_id.id,
            'order_date':fields.Datetime.now(),
            'food_list_id': [
                Command.create({
                    'food_item_id':int(item['id']),
                    'food_quantity':int(item['quantity']),
                }) for item in cart
            ],
        })



    @http.route('/website/foodorder/success', type='http', auth='public', website=True)
    def foodorder_success(self, **kw):
        return request.render('hotel_management_system.foodorder_success_template')
