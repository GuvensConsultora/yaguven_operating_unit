from odoo import fields, models


class StockWarehouse(models.Model):
    _inherit = "stock.warehouse"

    operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa",
        domain="[('company_id', '=', company_id)]",
        ondelete="restrict",
        help="Sucursal a la que pertenece el almacén. Filtro duro: el usuario solo "
             "ve los almacenes de sus UOs (más los sin UO), salvo que tenga el "
             "perfil 'Ve todas las UOs'.",
    )
