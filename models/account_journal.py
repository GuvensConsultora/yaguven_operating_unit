from odoo import fields, models


class AccountJournal(models.Model):
    _inherit = "account.journal"

    operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa",
        domain="[('company_id', '=', company_id)]",
        ondelete="restrict",
        help="Sucursal a la que pertenece el diario. Todo asiento, factura o pago "
             "que pase por este diario hereda esta UO automáticamente. En AR, el "
             "diario de ventas también lleva el punto de venta de la sucursal "
             "(mismo CUIT, distinto PV).",
    )
