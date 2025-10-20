# -*- coding: utf-8 -*-
from odoo import api, fields, models

class SaleOrder(models.Model):
    _inherit = "sale.order"

    vehicle_id = fields.Many2one("vehicle.vehicle", string="السيارة المباعة", help="اختيار السيارة يضيف سطر بيع تلقائيًا بالمنتج المرتبط أو آخر منتج من المشتريات.")

    def _vehicle_purchase_product(self, vehicle):
        pol = self.env["purchase.order.line"].search([("vehicle_id", "=", vehicle.id)], order="id desc", limit=1)
        return pol.product_id

    @api.onchange("vehicle_id")
    def _onchange_vehicle_id(self):
        for order in self:
            v = order.vehicle_id
            if not v:
                continue
            if order.order_line.filtered(lambda l: l.vehicle_id == v):
                continue
            product = v.product_id or self._vehicle_purchase_product(v)
            if not product:
                return
            taxes = product.taxes_id
            tax_cmd = [(6, 0, taxes.ids)] if taxes else [(5, 0, 0)]
            line_vals = {
                "name": v.display_name or v.name or "سيارة",
                "product_id": product.id,
                "product_uom_qty": 1.0,
                "price_unit": v.sale_price or 0.0,
                "tax_id": tax_cmd,
                "vehicle_id": v.id,
            }
            if order.id:
                self.env["sale.order.line"].create(dict(line_vals, order_id=order.id))
            else:
                order.order_line = [(0, 0, line_vals)]
