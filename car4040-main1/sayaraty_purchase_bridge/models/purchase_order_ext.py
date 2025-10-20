# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    purchase_car_mode = fields.Boolean(string='شراء سيارة', help='تفعيل وضع شراء سيارة لإظهار زر إنشاء سيارة على السطور')

    def action_receive_vehicle(self):
        for order in self:
            if order.state != 'purchase':
                raise UserError(_('لا يمكن الاستلام إلا بعد تأكيد أمر الشراء.'))
            vehicles = order.order_line.mapped('vehicle_id').filtered(lambda v: v and v.state != 'available')
            if not vehicles:
                order.message_post(body=_('لا توجد سيارات بحاجة إلى تحويل الحالة.'))
                continue
            for v in vehicles:
                old = v.state
                v.state = 'available'  # في المخزن
                v.message_post(body=_('تم تحويل الحالة من %s إلى %s عبر أمر الشراء %s') % (old, 'available', order.name))
            order.message_post(body=_('تم استلام السيارات (%s) وتحويلها إلى في المخزن.') % (', '.join(vehicles.mapped('display_name'))))
        return True
