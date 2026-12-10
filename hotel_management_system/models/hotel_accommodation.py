from odoo import api, fields, Command, models, _
from dateutil.relativedelta import relativedelta
from datetime import date, timedelta
from odoo.exceptions import UserError

class HotelAccommodation(models.Model):
    _name = 'hotel.accommodation'
    _description = 'Hotel Accommodation'
    _rec_name = 'booking_ref'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    active = fields.Boolean(default=True)
    booking_ref = fields.Char(string="Reference Number", default=lambda self: _('New'), readonly=True, copy=False)
    guest_id = fields.Many2one('res.partner', string="Guest")
    guest_count = fields.Integer(string="Guest Count")
    check_in = fields.Datetime(string="Check In",readonly=True)
    check_out = fields.Datetime(string="Check Out",store=True,readonly=True)
    bed_type = fields.Selection([('single','Single'),('double','Double'),('dormitory','Dormitory')],string="Bed Type")
    facility_ids = fields.Many2many('rooms.facilities',string="Facilities")
    room_id = fields.Many2one('hotel.room',string="Rooms",
                    domain="[('bed_type','=',bed_type),('facility_ids','=',facility_ids),('state','=','available')] if bed_type and facility_ids else [('bed_type','=',bed_type),('state','=','available')] if bed_type else  [('facility_ids','=',facility_ids),('state','=','available')] if facility_ids else [('state','=','available')]")
    state = fields.Selection([('draft','Draft'),('check-in','Check-In'),
                              ('check-out','Check-Out'),('cancel','Cancel')],default='draft',string="State")
    address_proof = fields.Binary(string='Address Proof', attachment=True)
    expected_days_of_stay = fields.Integer(string="Expected Days of Stay",default=1)
    expected_check_out_date = fields.Date(string="Expected Check Out Date", compute='_compute_expected_check_out_date',store=True)
    guest_name_ids = fields.One2many('hotel.guest','guest_detail_id',string="Guest Name")
    hotel_payment_ids = fields.One2many('hotel.payment','hotel_accommodation_id',string="Hotel Payment")
    invoice_id = fields.Many2one('account.move',string="Customer Invoice",readonly=True,copy=False)
    night_rent = fields.Float(related='room_id.night_rent')
    quantity = fields.Integer(compute="_compute_quantity", string="Quantity", store=True)
    invoice_count = fields.Integer(compute='_compute_invoice_count',string="Offer Count")
    payment_status = fields.Selection([('paid','Paid'),('not paid','Not Paid')],string="Payment Status",default="not paid",compute='_compute_payment_status')
    subtotal = fields.Float(compute='_compute_subtotal')
    convert_checkin = fields.Date(compute='_compute_convert_checkin',store=True)
    convert_checkout = fields.Date(compute='_compute_convert_checkout',store=True)
    cancelled_date = fields.Date(string="Cancelled Date")
    company_id = fields.Many2one(
        comodel_name="res.company", index=True, default=lambda self: self.env.company
    )


    def _compute_convert_checkin(self):
        """The function is used to convert the check in date and time to check in date """
        for record in self:
            if record.check_in:
                record.convert_checkin = record.check_in.date()

    def _compute_convert_checkout(self):
        """The function is used to convert the checkout date and time to check in date """
        for record in self:
            if record.check_out:
                record.convert_checkout = record.check_out.date()


    def days_update(self):
        """The function is used to update the days of stay"""
        record=self.search([('check_in','!=',False),('state','=','check-in')])
        for rec in record:
            if rec.check_in:
                days = (fields.Date.today()-rec.check_in.date()).days
                rec.quantity = days



    @api.depends('invoice_id.payment_state')
    def _compute_payment_status(self):
        """The function is used to state whether the invoice state is in paid or not"""
        if self.invoice_id.payment_state == 'paid':
            self.payment_status = 'paid'
        else:
            self.payment_status = 'not paid'



    @api.depends('check_in','expected_days_of_stay')
    def _compute_expected_check_out_date(self):
        """ These function is used to calculate expected check out date
        param : check in date of the accommodation
        param : expected days of stay in accommodation
        return : calculated expected check out date
        """
        for record in self:
            if record.check_in and record.expected_days_of_stay:
                record.expected_check_out_date = record.check_in + relativedelta(days=record.expected_days_of_stay)
            else:
                record.expected_check_out_date = False


    @api.depends('check_out','check_in')
    def _compute_quantity(self):

        """These function calculates compute total days of stay
        param : check out date of the accommodation
        param : check in date of the accommodation
        return : total number of days stayed
        """
        for record in self:
            if record.check_in and record.check_out:
                if (record.check_out.date() - record.check_in.date()).days == 0:
                    # print("hy")
                    record.quantity = 1
                else:
                    record.quantity = (record.check_out.date() - record.check_in.date()).days
            else:
                record.quantity = 1



    @api.model_create_multi
    def create(self, vals_list):

        """These function used for generating sequence numbers
        return : booking reference number for each booking
        """
        for vals in vals_list:
            if vals.get('booking_ref', _('New')) == _('New'):
                vals['booking_ref'] = self.env['ir.sequence'].next_by_code('hotel.accommodation')
            return super(HotelAccommodation, self).create(vals_list)



    @api.depends('night_rent', 'quantity')
    def _compute_subtotal(self):
        """The function is used to calculate the subtotal
        param : night rent amount of the accommodation
        param : total days stayed in accommodation"""
        for record in self:
            if record.quantity:
                record.subtotal = record.quantity * record.night_rent




    def checkin_action(self):
        """ The function is used for check in button
        return : Raise error when required field is missing
        """
        self.state="check-in"
        self.room_id.state = 'not available'
        self.check_in = fields.Datetime.now()
        self.guest_id.is_hotel_guest = True
        if not self.address_proof:
            raise UserError("Address proof must be attached")
        if self.guest_count != len(self.guest_name_ids):
            raise UserError("Please provide all guest details")


        room_rent = self.env['hotel.payment'].create({
            'description':"Room rent",
            'UoM': "Units",
            'quantity': self.quantity,
            'price': self.night_rent,
            'subtotal': self.subtotal,
            'hotel_accommodation_id': self.id,
            'order_reference':self.booking_ref,
        })

        for record in self.facility_ids:
            facility_charge =self.env['hotel.payment'].create({
                'description':record.facility_name,
                'UoM': "Units",
                'quantity': 1,
                'price': record.price,
                'subtotal': record.price,
                'hotel_accommodation_id': self.id,
            })


        mail_template = self.env.ref('hotel_management_system.mail_template_for_checkin')
        mail_template.send_mail(self.id, force_send=True)

    def checkout_action(self):
        """The function is used for check out button
            return : An invoice for the particular accommodation"""
        self.check_out = fields.Datetime.now()
        self.room_id.state = 'available'
        payment = self.env['hotel.payment'].search([('order_reference', '=', self.booking_ref)])
        payment.write({'quantity': self.quantity})
        payment.write({'subtotal': self.subtotal})

        food_expenses = self.env['hotel.payment'].search([('hotel_accommodation_id', '=', self.id)])
        invoice_lines = []

        for record in food_expenses:
            invoice_lines.append(
                Command.create({
                    'name': record.description,
                    'quantity': record.quantity,
                    'price_unit': record.price,
                })
            )

        self.ensure_one()
        invoice = self.env['account.move'].create({
            'move_type': 'out_invoice',
            'partner_id': self.guest_id.id,
            'invoice_date': fields.Date.today(),
            'invoice_line_ids': invoice_lines,
        })

        self.invoice_id=invoice.id
        self.state = "check-out"
        return {
             'name' : 'Customer Invoice' ,
             'type' : 'ir.actions.act_window' ,
             'res_model' : 'account.move' ,
             'view_mode' : 'form' ,
             'res_id' : invoice.id ,
             'target' : 'current',
        }



    def cancel_action(self):
        """The function is used for cancel button
           return : stage changes to cancel when clicked"""
        self.state='cancel'
        self.cancelled_date = fields.Date.today()



    def action_invoice_button(self):

        """The function is used for returning the invoice button when clicked on smart tab
            return : An invoice for the particular accommodation"""

        return {
             'name' : 'Customer Invoice' ,
             'type' : 'ir.actions.act_window' ,
             'res_model' : 'account.move' ,
             'view_mode' : 'form' ,
             'res_id' : self.invoice_id.id ,
             'target' : 'current',
        }


    @api.depends('invoice_id')
    def _compute_invoice_count(self):
        """The function is used to calculate the invoice count"""
        for record in self:
            record.invoice_count = len(record.invoice_id)


    def send_mail(self):
        """The function is used for sending mail when the expected checkout date is today"""
        print(self)
        record=self.search([('check_in','!=',False),('state','=','check-in')])
        print(record)
        for rec in record:
            if rec.expected_check_out_date == fields.Date.today():
                mail_template = self.env.ref('hotel_management_system.mail_template_for_guest')
                mail_template.send_mail(rec.id, force_send=True)


    def auto_archive(self):
        """The function is used for auto archive the bookings that are canceled 2 days ago"""
        record = self.search([('state','=','cancel')])
        for rec in record:
            if fields.Date.today() == rec.cancelled_date + relativedelta(days=2):
                rec.active = False
































