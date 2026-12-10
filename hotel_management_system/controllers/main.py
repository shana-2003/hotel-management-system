import json
from odoo import http
from odoo.http import request
from odoo.http.stream import content_disposition
from odoo.tools import html_escape

class XLSXReportController(http.Controller):
    @http.route('/xlsx_reports', type='http', auth='user',
                csrf=False)
    def get_report_xlsx(self, model, options, output_format, report_name,
                        token='ads'):
        """ Return data to python file passed from the javascript"""
        print("jgda", model, options, output_format, report_name, token)
        session_unique_id = request.session.uid
        report_object = request.env[model].with_user(session_unique_id)
        options = json.loads(options)
        try:
            if output_format == 'xlsx':
                response = request.make_response(
                    None,
                    headers=[('Content-Type', 'application/vnd.ms-excel'), (
                        'Content-Disposition',
                        content_disposition(f"{report_name}.xlsx"))
                             ]
                )
                report_object.get_xlsx_report(options, response)
                response.set_cookie('fileToken', 'dummy token')
                return response
        except Exception:
            error = {
                'code': 200,
                'message': 'Odoo Server Error',
            }
            return request.make_response(html_escape(json.dumps(error)))


class WebsiteCustomerForm(http.Controller):
    @http.route('/website/customer/form', type='http', auth='public', website=True)
    def booking_form(self, **kw):
        """Render the customer creation form"""
        return request.render('hotel_management_system.hotel_booking_form_template')
    @http.route('/website/customer/create', type='http', auth='public', methods=['POST'], website=True, csrf=True)
    def create_booking(self, **post):
        """Handle form submission and create a new customer"""
        # guest_id = post.get('guest_name')
        check_in = post.get('check_in')
        expected_days_of_stay = post.get('expected_days_of_stay')
        bed_type = post.get('bed_type')
        facility_id = post.get('facility_id')
        # room_num = post.get('room_num')
        check_in_string = str(check_in)
        new=check_in_string.replace('T', ' ')
        if not check_in:
            # If name is missing, redirect back to form with an error message
            return request.render('hotel_management_system.hotel_booking_form_template', {
                'error': 'check in date is  required!'
            })
        request.env['hotel.accommodation'].sudo().create({
            'guest_id': self.env.user.partner_id.id,
            'check_in': new,
            'expected_days_of_stay': expected_days_of_stay or False,
            'bed_type': bed_type or False,
            'facility_ids': (6, 0, facility_id) or False,
        })
        return request.render('hotel_management_system.booking_success_template')

