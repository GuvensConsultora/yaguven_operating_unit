from odoo import fields, models


class PosPayment(models.Model):
    _inherit = "pos.payment"

    # Guardado para poder agrupar y exportar el listado de cupones por sucursal desde Central.
    yg_operating_unit_id = fields.Many2one(
        related="session_id.config_id.operating_unit_id",
        string="Sucursal",
        store=True,
        index=True,
    )
