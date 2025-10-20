# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError

class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    vehicle_id = fields.Many2one('vehicle.vehicle', string='السيارة', readonly=True, copy=False)

    def action_open_vehicle_wizard_from_line(self):
        self.ensure_one()
        if not self.order_id:
            raise UserError(_('السطر غير مرتبط بأمر شراء.'))
        return {
            'type': 'ir.actions.act_window',
            'name': _('إنشاء سيارة'),
            'res_model': 'purchase.create.vehicle.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_order_id': self.order_id.id,
                'default_line_id': self.id,
            },
        }
