# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    vehicle_profit_margin = fields.Monetary(
        string="هامش ربح السيارة",
        currency_field='currency_id',
        compute="_compute_vehicle_profit_margin",
        store=False,
        help="القيمة من السيارة المختارة في رأس أمر البيع."
    )

    def _compute_vehicle_profit_margin(self):
        for line in self:
            vehicle = line.order_id.vehicle_id
            line.vehicle_profit_margin = vehicle.profit_margin if vehicle else 0.0
