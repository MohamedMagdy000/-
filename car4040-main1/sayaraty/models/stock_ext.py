from odoo import models

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def button_validate(self):
        res = super().button_validate()
        Vehicle = self.env['vehicle.vehicle']
        for picking in self:
            for move_line in picking.move_line_ids:
                pol = move_line.move_id.purchase_line_id
                if pol and pol.product_id.product_tmpl_id.is_vehicle:
                    vehicle = Vehicle.search([('purchase_line_id','=',pol.id)], limit=1, order='id desc')
                    if vehicle:
                        lot = move_line.lot_id
                        vals = {
                            'state': 'available',
                            'picking_id': picking.id,
                            'location_id': picking.location_dest_id.id,
                        }
                        if lot and not vehicle.vin:
                            vals.update({'vin': lot.name, 'lot_id': lot.id})
                        vehicle.write(vals)
        return res