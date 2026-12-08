from odoo import models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def fx_attach_tag_ids(self, tag_ids):
        self.write({'tag_ids': [(6, 0, tag_ids)]})

    def fx_add_line_vals(self, vals):
        self.write({'order_line': [(0, 0, vals)]})
