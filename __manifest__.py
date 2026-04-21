{
    'name': 'customer_vendor_filter',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'Customer vendor filter',
    'depends': ['base','sale','purchase'],
    # 'application': True,
    'installable': True,
    'sequence' : 1,
    'data': [
        'security/ir.model.access.csv',
        'views/customer_filter_settings_view.xml',
        'views/sale_order_view.xml',
        'views/purchase_order_view.xml',
    ]
}