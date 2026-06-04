from odoo import api, fields, models
from odoo.exceptions import ValidationError


class ResUsers(models.Model):
    _inherit = "res.users"

    operating_unit_ids = fields.Many2many(
        comodel_name="operating.unit",
        relation="operating_unit_users_rel",
        column1="user_id",
        column2="operating_unit_id",
        string="Unidades Operativas",
        help="Sucursales a las que pertenece el usuario. Con el filtro duro de "
             "almacén/POS, solo ve los de estas UOs (más los sin UO). El perfil "
             "'Ve todas las UOs' saltea el filtro.",
    )
    default_operating_unit_id = fields.Many2one(
        comodel_name="operating.unit",
        string="Unidad Operativa por defecto",
        help="UO que se precarga en los documentos del usuario cuando no la "
             "determina el diario / almacén / POS.",
    )

    @api.constrains("default_operating_unit_id", "operating_unit_ids")
    def _check_default_operating_unit(self):
        for user in self:
            default = user.default_operating_unit_id
            if default and default not in user.operating_unit_ids:
                raise ValidationError(
                    "La Unidad Operativa por defecto debe estar entre las "
                    "Unidades Operativas asignadas al usuario."
                )
