from odoo import fields,models, Command, api, _
class FoodOrder(models.Model):
    _name = "food.order"
    _description = "food order"
    _rec_name = "room_id"

    food_ref_id = fields.Char(string="Reference Number", default=lambda self: _('New'), readonly=True, copy=False, help="Reference Number of the food order")
    room_id = fields.Many2one('hotel.accommodation',string="Room",required=True,
                              domain="[('state','=','check-in')]", ondelete='cascade')
    hotel_room_id = fields.Many2one('hotel.room',related="room_id.room_id",string="Hotel Room")
    guest_id = fields.Many2one('res.partner',string="Guest")
    order_date = fields.Datetime(default=fields.Datetime.now())
    food_category_ids = fields.Many2many(
        'food.category',string="Food Category" )
    food_name_id = fields.Many2many('food.item',string="Food Item", domain="[('category_id','=',food_category_ids)]")
    food_list_id = fields.One2many('food.list', 'food_order_id', string="Food Item")
    state = fields.Selection([('draft','Draft'),('confirm','Confirm') ],
                             default='draft',string="State")
    company_id = fields.Many2one(
        comodel_name="res.company", required=True, index=True, default=lambda self: self.env.company
    )

    @api.model_create_multi
    def create(self, vals_list):

        """These function used for generating sequence numbers
        return : booking reference number for each booking
        """

        for vals in vals_list:
            if vals.get('food_ref_id', _('New')) == _('New'):
                vals['food_ref_id'] = self.env['ir.sequence'].next_by_code('food.order')
            return super(FoodOrder, self).create(vals_list)


    def confirm_action(self):
        """The function is used to create records in hotel payment model when confirm button is clicked"""
        self.state = 'confirm'
        price = sum(self.food_list_id.mapped('subtotal'))
        food_expense = self.env['hotel.payment'].create({
            'description':"Food Expense",
            'price': price,
            'hotel_accommodation_id': self.room_id.id,
            'quantity':1,
            'UoM':"units",
            'order_reference':self.food_ref_id,
            'subtotal':price,
        })

    @api.onchange('room_id')
    def _onchange_room_id(self):
        """The Function is used to assign the guest automatically in food order form"""
        if self.room_id:
            self.guest_id = self.room_id.guest_id

    @api.onchange('food_category_ids')
    def _onchange_food_category_ids(self):
        """The Function is used to display food item based on its category"""
        self.food_name_id = self.env['food.item'].search([('category_id', 'in', self.food_category_ids)])
















