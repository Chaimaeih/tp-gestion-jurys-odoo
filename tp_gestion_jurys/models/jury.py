from odoo import models, fields

class TpJury(models.Model):
    _name = "tp.jury"
    _description = "Gestion des jurys"

    name = fields.Char(
        string="Nom du jury",
        required=True
    )

    responsable_id = fields.Many2one(
        comodel_name="res.users",
        string="Responsable",
        default=lambda self: self.env.user,
        required=True
    )

    date_jury = fields.Date(
        string="Date du jury",
        default=fields.Date.today,
        required=True
    )

    statut = fields.Selection(
        [
            ("nouveau", "Nouveau"),
            ("en_cours", "En cours"),
            ("termine", "Terminé"),
        ],
        string="Statut",
        default="nouveau",
        required=True
    )
