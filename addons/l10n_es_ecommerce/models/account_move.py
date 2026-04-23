# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import models, fields, api
import logging
_logger = logging.getLogger(__name__)

class AccountMove(models.Model):
    _inherit = 'account.move'
    @api.depends('partner_id', 'line_ids.balance','journal_id')
    def _compute_l10n_es_is_simplified(self):
        for move in self:
            res = super()._compute_l10n_es_is_simplified()
            move.l10n_es_is_simplified = res or (move.journal_id.get_external_id().get(move.journal_id.id) == 'l10n_es_ecommerce.simplified_journal')
