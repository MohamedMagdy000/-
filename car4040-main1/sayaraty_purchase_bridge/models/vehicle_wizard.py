# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError

class PurchaseCreateVehicleWizard(models.TransientModel):
    _name = 'purchase.create.vehicle.wizard'
    _description = 'شراء عربية - إنشاء سيارة من أمر الشراء'

    order_id = fields.Many2one('purchase.order', string='أمر الشراء', required=True)
    line_id = fields.Many2one('purchase.order.line', string='سطر الشراء', required=True,
                              domain="[('order_id','=',order_id)]")

    name = fields.Char(string='اسم السيارة', required=True)
    vin = fields.Char(string='رقم الشاسيه (VIN)')
    plate_no = fields.Char(string='رقم اللوحات')
    model_year = fields.Char(string='الموديل/سنة الصنع')
    color = fields.Char(string='اللون')
    used = fields.Boolean(string="مستعملة", help="تحديد ما إذا كانت السيارة مستعملة")


    price_tax_included = fields.Monetary(string='سعر الشراء (شامل الضريبة)', currency_field='currency_id', readonly=True)
    currency_id = fields.Many2one('res.currency', string='العملة', readonly=True)

    @api.onchange('line_id')
    def _onchange_line(self):
        if self.line_id:
            pname = self.line_id.product_id.display_name or ''
            desc = self.line_id.name or ''
            self.name = (pname + ' - ' + desc).strip(' -')
            self.currency_id = self.line_id.order_id.currency_id
            self.price_tax_included = self.line_id.price_total
        else:
            self.price_tax_included = 0.0
            self.currency_id = False
            self.name = False

    def action_create_vehicle(self):
        self.ensure_one()
        line = self.line_id
        if not line:
            raise UserError(_('يجب اختيار سطر شراء.'))
        if line.vehicle_id:
            raise UserError(_('تم إنشاء سيارة بالفعل لهذا السطر.'))

        vals = {
            'name': self.name,
            'vin': self.vin,
            'plate_no': self.plate_no,
            'model_year': self.model_year,
            'color': self.color,
            'used': self.used,
            'price': line.price_total or 0.0,
            'currency_id': line.order_id.currency_id.id,
            'state': 'draft',
        }
        vehicle = self.env['vehicle.vehicle'].create(vals)
        line.vehicle_id = vehicle.id
        line.order_id.message_post(body=_('تم إنشاء سيارة من سطر الشراء: <b>%s</b>') % (vehicle.display_name,))
        return {'type': 'ir.actions.act_window_close'}
