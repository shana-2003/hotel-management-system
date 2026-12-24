# -*- coding: utf-8 -*-
import json
from odoo import http
from odoo.http import request
from odoo.tools import html_escape
class WebsiteRoom(http.Controller):
   @http.route('/get_product_categories', auth="public", type='jsonrpc',
               website=True)
   def get_room_details(self):
       """Get the website categories for the snippet."""
       room_records = request.env[
           'hotel.room'].sudo().search_read(
           [], fields=['room_number', 'room_image','bed_type','night_rent','facility_ids','id']
       )
       for room in room_records:
           facilities = request.env['rooms.facilities'].sudo().browse(room['facility_ids'])
           room['facility_names']=facilities.mapped('facility_name')
       values = {
           'categories': room_records,
       }
       return values

