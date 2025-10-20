from odoo import models, fields

class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_post(self):
        res = super().action_post()
        if self.move_type == 'in_invoice':
            Cost = self.env['vehicle.cost']
            Vehicle = self.env['vehicle.vehicle']
            for line in self.invoice_line_ids:
                pol = line.purchase_line_id
                if pol and pol.product_id.product_tmpl_id.is_vehicle:
                    veh = Vehicle.search([('purchase_line_id','=',pol.id)], limit=1)
                    if veh:
                        Cost.create({
                            'vehicle_id': veh.id,
                            'date': self.invoice_date or self.date or fields.Date.context_today(self),
                            'cost_type': 'fees',
                            'description': line.name or 'تكلفة شراء',
                            'vendor_bill': self.name or self.ref or str(self.id),
                            'amount': abs(line.price_subtotal),
                            'currency_id': self.currency_id.id,
                        })
        return res