from odoo import api, fields, models


class FxLegacyNote(models.Model):
    _name = "fx.legacy.note"
    _description = "Fixture Legacy API Model"

    name = fields.Char(required=True, track_visibility='onchange')
    state = fields.Selection(
        [('draft', 'Draft'), ('done', 'Done')], default='draft'
    )

    @api.multi
    def action_mark_done(self):
        for rec in self:
            rec.state = 'done'
        return True

    @api.one
    def action_single_flag(self):
        self.name = f'{self.name}-ok'
