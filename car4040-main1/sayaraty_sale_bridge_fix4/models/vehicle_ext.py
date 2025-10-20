# -*- coding: utf-8 -*-
from odoo import fields, models

class Vehicle(models.Model):
    _inherit = 'vehicle.vehicle'

    product_id = fields.Many2one('product.product', string='المنتج المرتبط', domain=[('sale_ok','=',True)], help='اربط السيارة بمنتج يدويًا ليُستخدم تلقائيًا في سطر البيع.')

    def name_get(self):
        res = []
        for v in self:
            label = v.product_id.display_name if v.product_id else (v.name or 'Vehicle')
            res.append((v.id, label))
        return res
