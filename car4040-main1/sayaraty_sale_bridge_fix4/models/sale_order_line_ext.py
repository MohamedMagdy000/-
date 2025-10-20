# -*- coding: utf-8 -*-
from odoo import api, fields, models

class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    vehicle_id = fields.Many2one("vehicle.vehicle", string="السيارة")
    is_used_vehicle = fields.Boolean(string="سيارة مستعملة", compute="_compute_is_used", store=True)

    @api.depends("vehicle_id", "vehicle_id.used")
    def _compute_is_used(self):
        for line in self:
            line.is_used_vehicle = bool(line.vehicle_id.used) if line.vehicle_id else False
