from odoo import fields, models


class PosConfig(models.Model):
    _inherit = "pos.config"

    operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa",
        domain="[('company_id', '=', company_id)]",
        ondelete="restrict",
        help="Sucursal a la que pertenece el punto de venta. Filtro duro: el cajero "
             "solo ve las cajas de sus UOs (más las sin UO), salvo perfil 'Ve todas "
             "las UOs'. La UO viaja desde el POS a sus órdenes y cobros.",
    )
