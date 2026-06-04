from odoo import api, fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa",
        compute="_compute_operating_unit_id",
        store=True,
        readonly=False,
        domain="[('company_id', '=', company_id)]",
        ondelete="restrict",
        help="Sucursal del documento. Se hereda del diario; se puede ajustar a mano.",
    )

    @api.depends("journal_id")
    def _compute_operating_unit_id(self):
        # El diario es el portador: baja su UO al asiento. Si el diario no tiene UO,
        # se respeta lo que haya (no se borra una asignación manual).
        for move in self:
            if move.journal_id.operating_unit_id:
                move.operating_unit_id = move.journal_id.operating_unit_id


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa",
        compute="_compute_operating_unit_id",
        store=True,
        readonly=False,
        domain="[('company_id', '=', company_id)]",
        ondelete="restrict",
        help="Sucursal de la línea. Se hereda del asiento; editable por línea.",
    )

    @api.depends("move_id.operating_unit_id")
    def _compute_operating_unit_id(self):
        for line in self:
            if line.move_id.operating_unit_id:
                line.operating_unit_id = line.move_id.operating_unit_id
