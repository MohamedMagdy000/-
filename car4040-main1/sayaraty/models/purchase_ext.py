from odoo import models

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    def button_confirm(self):
        res = super().button_confirm()
        Vehicle = self.env['vehicle.vehicle']
        for order in self:
            for line in order.order_line:
                if line.product_id.product_tmpl_id.is_vehicle and int(line.product_qty) > 0:
                    for _ in range(int(line.product_qty)):
                        Vehicle.create({
                            'name': line.name or line.product_id.display_name,
                            'purchase_id': order.id,
                            'purchase_line_id': line.id,
                            'state': 'purchased',
                            'currency_id': order.currency_id.id,
                            'price': line.price_unit or 0.0,
                            'company_id': order.company_id.id if hasattr(order, 'company_id') else False,
                        })
        return res