from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa",
        compute="_compute_operating_unit_id",
        store=True,
        readonly=False,
        domain="[('company_id', '=', company_id)]",
        ondelete="restrict",
        help="Sucursal del pedido. Se hereda del almacén; si no, de la UO por "
             "defecto del vendedor. Editable.",
    )

    @api.depends("warehouse_id", "user_id")
    def _compute_operating_unit_id(self):
        # Portador estructural: el almacén (sucursal que despacha). Si no tiene UO,
        # cae a la UO por defecto del vendedor. No borra una asignación manual.
        for order in self:
            ou = (
                order.warehouse_id.operating_unit_id
                or order.user_id.default_operating_unit_id
            )
            if ou:
                order.operating_unit_id = ou


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa",
        compute="_compute_operating_unit_id",
        store=True,
        readonly=False,
        domain="[('company_id', '=', company_id)]",
        ondelete="restrict",
        help="Sucursal de la línea. Se hereda del pedido; editable por línea.",
    )

    @api.depends("order_id.operating_unit_id")
    def _compute_operating_unit_id(self):
        for line in self:
            if line.order_id.operating_unit_id:
                line.operating_unit_id = line.order_id.operating_unit_id
