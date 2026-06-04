from odoo import api, fields, models


class OperatingUnit(models.Model):
    _name = "operating.unit"
    _description = "Unidad Operativa (sucursal)"
    _order = "code, name"

    name = fields.Char(
        string="Nombre",
        required=True,
        translate=False,
    )
    code = fields.Char(
        string="Código",
        required=True,
        help="Código corto de la sucursal. Único por compañía.",
    )
    company_id = fields.Many2one(
        comodel_name="res.company",
        string="Compañía",
        required=True,
        default=lambda self: self.env.company,
        ondelete="cascade",
    )
    active = fields.Boolean(
        string="Activo",
        default=True,
    )

    _sql_constraints = [
        (
            "code_company_uniq",
            "unique (code, company_id)",
            "El código de la Unidad Operativa debe ser único por compañía.",
        ),
    ]

    @api.depends("code", "name")
    def _compute_display_name(self):
        for ou in self:
            ou.display_name = f"[{ou.code}] {ou.name}" if ou.code else ou.name
