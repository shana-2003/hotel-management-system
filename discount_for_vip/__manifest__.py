{
    'name': "Discount For VIP",
    'application': True,
    'sequence':-20,
    'depends': [
        'base',
        'sale'
    ],
    'data': [
            'views/res_partner_views.xml',
            'views/res_config_settings_views.xml'
    ]

}