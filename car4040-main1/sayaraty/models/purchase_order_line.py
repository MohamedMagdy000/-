
from odoo import api, fields, models

class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    x_is_vehicle = fields.Boolean(string="هل هي سيارة؟")
    x_vehicle_desc = fields.Char(string="وصف السيارة")
    x_vin = fields.Char(string="رقم الشاسية (VIN)")
    x_plate_no = fields.Char(string="رقم اللوحات")
    x_model_year = fields.Char(string="الموديل/سنة الصنع")
    x_color = fields.Char(string="اللون")

    @api.onchange('x_is_vehicle', 'product_id', 'x_vehicle_desc')
    def _onchange_vehicle_name_fill(self):
        for line in self:
            if line.x_is_vehicle:
                base_name = line.product_id.display_name or (line.product_id.name or '')
                desc = line.x_vehicle_desc or ''
                composed = f"{base_name} - {desc}" if desc else base_name
                line.name = composed
