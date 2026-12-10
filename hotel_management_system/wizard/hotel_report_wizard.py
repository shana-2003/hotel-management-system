import io
import json
import xlsxwriter
from datetime import datetime, date
from odoo import api, fields, models, tools
from odoo.tools import date_utils, json_default
from dateutil.rrule import rrule, DAILY
class HotelReportWizard(models.TransientModel):
    _name = "hotel.report.wizard"
    _description = "Hotel Report Wizard"

    guest_ids = fields.Many2many('res.partner',  domain="[('is_hotel_guest','=',True)]", string="Guest Name")
    date_from = fields.Date(string="Date From")
    date_to = fields.Date(string="Date To")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )
    state = fields.Selection([('draft', 'Draft'), ('check-in', 'Check-In'),
                              ('check-out', 'Check-Out'), ('cancel', 'Cancel')], string="State")
    def get_data(self):
        query = """select 
                res_partner.name AS guest,
                hotel_accommodation.check_in,
                hotel_accommodation.check_out,
                hotel_accommodation.state
                FROM hotel_accommodation
                JOIN res_partner ON res_partner.id = hotel_accommodation.guest_id
                """
        conditions = []
        params = []
        guest_count = 0
        if self.guest_ids:
            conditions.append("hotel_accommodation.guest_id IN %s")
            params.append(tuple(self.guest_ids.ids))
            guest_count = len(self.guest_ids.ids)
            print(guest_count)


        if self.date_from:
            conditions.append("hotel_accommodation.check_in >= %s")
            params.append(self.date_from)
        if self.date_to:
            conditions.append("hotel_accommodation.check_in <= %s")
            params.append(self.date_to)

        if self.state:
            conditions.append("hotel_accommodation.state = %s")
            params.append(self.state)

        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        query += " ORDER BY hotel_accommodation.check_in"
        self.env.cr.execute(query, params)
        report = self.env.cr.dictfetchall()
        print(report)

        data = {'report': report,
                'date_from': self.date_from,
                'date_to': self.date_to,
                'guest_count': guest_count,
                }
        return data

    def action_view_report(self):
        data=self.get_data()
        print_action = self.env.ref('hotel_management_system.action_report_hotel_accommodation').report_action(None, data=data)
        print_action['close_on_report_download'] = True
        return print_action

    def action_view_excel_report(self):
        """
                Returns report action for the XLSX Attendance report
                Raises: ValidationError: if From Date > To Date
                Raises: ValidationError: if there is no attendance records
                Returns:
                    dict:  the XLSX report action
                """
        report_data = self.get_data()
        data = {
            'from_date': self.date_from,
            'to_date': self.date_to,
            'guest_ids': self.guest_ids.ids,
            'state': self.state,
            'docs' : report_data
        }

        print("Sdzfs")

        return {
            'type': 'ir.actions.report',
            'data': {'model': 'hotel.report.wizard',
                     'options': json.dumps(data, default=json_default),
                     'output_format': 'xlsx',
                     'report_name': 'Accommodation Report',
                     },
            'report_type': 'xlsx',
        }


    def get_xlsx_report(self, data, response):
        """
        Generates and writes an XLSX report to the response stream.
        """

        docs = data['docs']
        sl_no = 0
        count = data['docs']['guest_count']
        from_date = data['from_date']
        to_date = data['to_date']
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('docs')
        title = workbook.add_format({'bold': True,
                                     'font_size': 12,
                                     'align': 'center',})
        heading = workbook.add_format({'bold': True,
                                       'align': 'center',
                                       'border': 1,})
        normal = workbook.add_format({'align': 'center',
                                       'border': 1,})
        sheet.merge_range('A1:E1','Hotel Accommodation Report', title)
        sheet.write('A3','Date From')
        sheet.write('B3',str(from_date))
        sheet.write('A4','Date To')
        sheet.write('B4',str(to_date))
        if count == 1:
            sheet.write('A5', 'Guest')
            sheet.write('B5', docs['report'][0]['guest'])


        headers = ['SL No','Guest','Check-In','Check-Out','State']
        row = 7
        col = 0
        for header in headers:
            sheet.write(row, col, header, heading)
            col += 1

        for line in docs['report']:
            sl_no += 1
            row += 1
            print(line['guest'], line['check_in'], line['check_out'], line['state'])
            sheet.write(row,0,sl_no,normal)
            sheet.write(row,1,line['guest'],normal)
            sheet.write(row,2,line['check_in'],normal)
            sheet.write(row,3,line['check_out'],normal)
            sheet.write(row,4,line['state'],normal)
        sheet.set_column('A:A',10)
        sheet.set_column('B:B',25)
        sheet.set_column('C:C',22)
        sheet.set_column('D:D',22)

        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()
