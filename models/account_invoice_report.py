# -*- coding: utf-8 -*-
from odoo import fields, models
from odoo.tools import SQL


class AccountInvoiceReport(models.Model):
    """Unidad operativa en Facturación › Reportes › Análisis de facturas (pedido de Anael,
    30/11/2026): sale de la factura (account.move.operating_unit_id)."""
    _inherit = 'account.invoice.report'

    operating_unit_id = fields.Many2one('operating.unit', string='Unidad Operativa', readonly=True)

    def _select_list(self, table):
        return super()._select_list(table) + [
            SQL("%s AS operating_unit_id", table.move_id.operating_unit_id),
        ]
