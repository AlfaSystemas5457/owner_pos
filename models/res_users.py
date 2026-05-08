from odoo import api, fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    pos_terminal_access = fields.Selection(
        [
            ("total", "Acceso Total a Terminal POS"),
            ("own", "Acceso a Terminal POS Propia"),
        ],
        string="Acceso a Terminal POS",
        default="own",
    )

    def write(self, vals):
        if "pos_terminal_access" in vals:
            old_values = {user.id: user.pos_terminal_access for user in self}
            result = super(ResUsers, self).write(vals)
            for user in self:
                old_value = old_values[user.id]
                new_value = vals.get("pos_terminal_access")
                if old_value != new_value:
                    if old_value == "total":
                        user._remove_group("owner_pos.access_total_pos_terminal")
                    elif old_value == "own":
                        user._remove_group("owner_pos.access_pos_terminal_owner")
                    if new_value == "total":
                        user._add_group("owner_pos.access_total_pos_terminal")
                    elif new_value == "own":
                        user._add_group("owner_pos.access_pos_terminal_owner")
            return result
        return super(ResUsers, self).write(vals)

    @api.model_create_multi
    def create(self, vals_list):
        users = super(ResUsers, self).create(vals_list)
        for user, vals in zip(users, vals_list):
            if vals.get("pos_terminal_access") == "total":
                user._add_group("owner_pos.access_total_pos_terminal")
            elif vals.get("pos_terminal_access") == "own":
                user._add_group("owner_pos.access_pos_terminal_owner")
        return users

    def _add_group(self, group_xml_id):
        group = self.env.ref(group_xml_id, raise_if_not_found=False)
        if group and group not in self.group_ids:
            self.sudo().write({"group_ids": [(4, group.id)]})

    def _remove_group(self, group_xml_id):
        group = self.env.ref(group_xml_id, raise_if_not_found=False)
        if group and group in self.group_ids:
            self.sudo().write({"group_ids": [(3, group.id)]})
