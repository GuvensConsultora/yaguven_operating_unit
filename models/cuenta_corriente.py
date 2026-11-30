# -*- coding: utf-8 -*-
"""Botón «Cuenta corriente» en el contacto (pedido de Anael, 30/11/2026): la lista de todos
los movimientos a cobrar y a pagar del contacto, conciliados y sin conciliar, con el
emparejamiento para conciliar desde ahí, como lo usaba en Odoo 17."""
from odoo import _, fields, models


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    yg_operating_unit_id = fields.Many2one(
        related='move_id.operating_unit_id', string='Unidad Operativa')


class ResPartner(models.Model):
    _inherit = 'res.partner'

    def action_yg_cuenta_corriente(self):
        self.ensure_one()
        partner = self.commercial_partner_id
        return {
            'type': 'ir.actions.act_window',
            'name': _('Cuenta corriente: %s', partner.display_name),
            'res_model': 'account.move.line',
            'view_mode': 'list',
            'views': [(self.env.ref('yaguven_operating_unit.view_move_line_list_cuenta_corriente').id, 'list')],
            'domain': [
                ('partner_id', 'child_of', partner.id),
                ('account_id.account_type', 'in', ('asset_receivable', 'liability_payable')),
                ('parent_state', '=', 'posted'),
                ('display_type', 'not in', ('line_section', 'line_subsection', 'line_note')),
            ],
            'context': {'search_default_partner_id': False, 'journal_type': 'general'},
        }
