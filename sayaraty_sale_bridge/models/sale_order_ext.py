# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = "sale.order"

    vehicle_id = fields.Many2one(
        "vehicle.vehicle",
        string="السيارة المباعة",
        domain=[("state", "=", "available")],
        help="اختيار السيارة هنا ينزّل المنتج المرتبط بها تلقائيًا من المشتريات على أول سطر في أمر البيع."
    )

    def _get_vehicle_product_from_purchase(self, vehicle):
        """Return product (product.product) linked to the latest POL for this vehicle.
        Fallback to vehicle.product_id or vehicle.product_tmpl_id.product_variant_id
        """
        Product = self.env['product.product']
        product = getattr(vehicle, 'product_id', False)
        if not product:
            tmpl = getattr(vehicle, 'product_tmpl_id', False)
            product = getattr(tmpl, 'product_variant_id', False) if tmpl else False

        # if it's a record of product.product, return it
        if product and product._name == 'product.product':
            return product

        pol = self.env['purchase.order.line'].search([
            ('vehicle_id', '=', vehicle.id),
            ('state', 'in', ['purchase', 'done']),
        ], order='create_date desc, id desc', limit=1)
        if pol and pol.product_id:
            return pol.product_id
        return False

    @api.onchange('vehicle_id')
    def _onchange_vehicle_id_fill_product_line(self):
        for order in self:
            if not order.vehicle_id:
                continue

            vehicle = order.vehicle_id
            product = order._get_vehicle_product_from_purchase(vehicle)
            if not product:
                raise UserError(_("لا يوجد منتج مرتبط بهذه السيارة من المشتريات."))

            # جهّز/حدّث أول سطر
            if not order.order_line:
                line_vals = {
                    'product_id': product.id,
                    'name': product.get_product_multiline_description_sale() if hasattr(product, 'get_product_multiline_description_sale') else product.display_name,
                    'product_uom': product.uom_id.id,
                    'product_uom_qty': 1.0,
                    'price_unit': product.lst_price,
                    'tax_id': [(5, 0, 0)],  # لا ضرائب
                }
                order.update({'order_line': [(0, 0, line_vals)]})
            else:
                line = order.order_line[0]
                line.product_id = product
                line.product_uom = product.uom_id
                line.product_uom_qty = line.product_uom_qty or 1.0
                line.price_unit = product.lst_price
                line.name = product.get_product_multiline_description_sale() if hasattr(product, 'get_product_multiline_description_sale') else product.display_name
                line.tax_id = [(5, 0, 0)]  # لا ضرائب
