from odoo import fields, models


class PosConfig(models.Model):
    _inherit = 'pos.config'

    user_id = fields.Many2one('res.users', string='Usuario asignado')
