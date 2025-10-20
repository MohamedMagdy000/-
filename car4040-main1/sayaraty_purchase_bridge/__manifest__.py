# -*- coding: utf-8 -*-
{
    'name': 'Sayaraty Purchase Bridge',
    'summary': 'شراء سيارة من سطر الشراء + زر تم الاستلام (Odoo 17 compatible)',
    'version': '17.0.6.0.0',
    'author': 'codesolutioneg + ChatGPT assist',
    'license': 'LGPL-3',
    'depends': ['purchase', 'mail', 'sayaraty'],
    'data': [
        'security/ir.model.access.csv',
        'views/purchase_views.xml',
    ],
    'application': False,
    'installable': True,
}
