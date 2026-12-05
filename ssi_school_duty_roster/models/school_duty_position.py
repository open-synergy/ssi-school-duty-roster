# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class SchoolDutyPosition(models.Model):
    """
    Represents a duty position (for example a gate or canteen duty) of
    one school. Duty positions are master data of a single school, so
    the same code may be reused by another school. A duty roster
    assigns employees to these positions for one academic year.
    """

    _name = "school_duty_position"
    _inherit = ["mixin.master_data"]
    _description = "School Duty Position"
    _order = "school_id, code, id"

    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        required=True,
        ondelete="restrict",
        help="School unit that owns this duty position. The code of the "
        "position is unique within this school.",
    )
    school_branch_id = fields.Many2one(
        string="School Branch",
        comodel_name="school_branch",
        related="school_id.branch_id",
        store=True,
        compute_sudo=True,
        help="Branch of the selected school, copied from the school.",
    )

    @api.constrains("code", "school_id")
    def _check_duplicate_code(self):
        """Enforce a duty position code unique within its school.

        Runs on every create or write touching ``code`` or
        ``school_id``. The ``/`` placeholder is skipped, any other code
        is counted among the other positions of the same school, so the
        same code may be used again in another school.

        :raises UserError: another position of the same school already
            uses this ``code``.
        """
        for record in self:
            if record.code == "/":
                continue
            criteria = record._get_duplicate_code_criteria()
            count_duplicate = self.search_count(criteria)
            if count_duplicate > 0:
                error_message = (
                    _(
                        """
Context: Create or update a duty position
Database ID: %s
Problem: Another duty position of this school already uses the code %s
Solution: Change the code or select another school
"""
                    )
                    % (record.id, record.code)
                )
                raise UserError(error_message)

    def _get_duplicate_code_criteria(self):
        """Build the domain of the other positions using the same code.

        Extension point: override to widen or narrow the duplicate scope.

        :return: search domain of the duplicates of this position
        """
        self.ensure_one()
        return [
            ("code", "=", self.code),
            ("id", "!=", self.id),
            ("code", "!=", "/"),
            ("school_id", "=", self.school_id.id),
        ]
