from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    is_vehicle = fields.Boolean(string="هذا المنتج سيارة", help="إذا كانت مفعّلة، سيتم إنشاء سجل سيارة تلقائيًا عند شراء هذا المنتج.")