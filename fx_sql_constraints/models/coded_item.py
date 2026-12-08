from odoo import fields, models


class FxCodedItem(models.Model):
    _name = "fx.coded.item"
    _description = "Fixture Coded Item"

    code = fields.Char(required=True)

    _sql_constraints = [
        ('code_uniq', 'unique(code)', 'Code must be unique.'),
    ]
