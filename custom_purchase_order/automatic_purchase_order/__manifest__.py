{
    'name': "Automatic Purchase Order",
    'application': True,
    'sequence':-13,
    'installable': True,
    'depends': ['base',
                'product',
                'purchase',
                'stock'
                ],
    'data': [
        'views/product_template_views.xml',
        'data/automation_action.xml',
    ]
}