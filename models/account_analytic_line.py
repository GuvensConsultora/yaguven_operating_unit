from odoo import api, fields, models


class AccountAnalyticLine(models.Model):
    _inherit = "account.analytic.line"

    operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa",
        compute="_compute_operating_unit_id",
        store=True,
        readonly=False,
        domain="[('company_id', '=', company_id)]",
        ondelete="restrict",
        help="Sucursal de la línea analítica. Se hereda de la línea contable de "
             "origen; editable. Permite el estado de resultados por UO.",
    )

    @api.depends("move_line_id.operating_unit_id")
    def _compute_operating_unit_id(self):
        # Las líneas analíticas contables nacen de una línea de asiento (move_line_id):
        # heredan su UO para que el resultado analítico quede cortado por sucursal.
        for line in self:
            if line.move_line_id.operating_unit_id:
                line.operating_unit_id = line.move_line_id.operating_unit_id
