{
    'name': "Custom Purchase Order",
    'application': True,
    'sequence':-12,
    'installable': True,
    'depends': [
                'base',
                'purchase',
                ],
    'data': [
        'data/ir_cron_data.xml',
        'views/purchase_order_views.xml',
        'views/purchase_order_menu.xml',
    ]
}