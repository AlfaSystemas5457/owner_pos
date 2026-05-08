from odoo import api, SUPERUSER_ID


def post_init_hook(env):
    group = env.ref("owner_pos.access_pos_terminal_owner", raise_if_not_found=False)
    if not group:
        return
    users = env["res.users"].search([("share", "=", False)])
    for user in users:
        if group not in user.group_ids:
            user.write({"group_ids": [(4, group.id)]})
