# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolDutyRoster(models.Model):
    """
    Represents the duty roster of one school for one academic year. The
    roster lists the employees assigned to the duty positions of the
    school, or marks a position as vacant, and goes through multiple
    approval before it is opened. A school can have only one roster
    that is not cancelled per academic year.
    """

    _name = "school_duty_roster"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_open",
        "mixin.transaction_confirm",
        "mixin.date_duration",
    ]
    _description = "School Duty Roster"

    # Multiple approval attribute
    _approval_from_state = "draft"
    _approval_to_state = "open"
    _approval_state = "confirm"
    _after_approved_method = "action_open"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_multiple_approval_page = True
    _automatically_insert_open_button = False

    # Attributes related to add element on form view automatically
    _statusbar_visible_label = "draft,confirm,open,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "done_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "action_done",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_open",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "open"

    # Mixin duration attribute
    _date_start_readonly = True
    _date_end_readonly = True
    _date_start_states_list = ["draft"]
    _date_start_states_readonly = ["draft"]
    _date_end_states_list = ["draft"]
    _date_end_states_readonly = ["draft"]

    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        ondelete="restrict",
        help="School unit the duty roster is made for.",
    )
    school_branch_id = fields.Many2one(
        string="School Branch",
        comodel_name="school_branch",
        related="school_id.branch_id",
        store=True,
        compute_sudo=True,
        help="Branch of the selected school, copied from the school.",
    )
    academic_year_id = fields.Many2one(
        string="Academic Year",
        comodel_name="school_academic_year",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        ondelete="restrict",
        help="Academic year the duty roster is made for. Selecting it "
        "fills the roster period.",
    )
    line_ids = fields.One2many(
        string="Duty Assignments",
        comodel_name="school_duty_roster_line",
        inverse_name="roster_id",
        readonly=True,
        states={"draft": [("readonly", False)]},
        copy=True,
        help="Duty positions of the school with the employee assigned to "
        "each of them during the roster period.",
    )

    @api.onchange("academic_year_id")
    def onchange_date_start(self):
        """Fill the period start with the start of the academic year."""
        self.date_start = False
        if self.academic_year_id:
            self.date_start = self.academic_year_id.date_start

    @api.onchange("academic_year_id")
    def onchange_date_end(self):
        """Fill the period end with the end of the academic year."""
        self.date_end = False
        if self.academic_year_id:
            self.date_end = self.academic_year_id.date_end

    def _get_duplicate_roster_criteria(self):
        """Build the domain of the other active rosters of the same pair.

        Extension point: override to widen or narrow the duplicate scope.
        A roster in any state except ``cancel`` is active, so a
        rejected roster still blocks a second one.

        :return: search domain of the duplicate rosters of this roster
        """
        self.ensure_one()
        return [
            ("school_id", "=", self.school_id.id),
            ("academic_year_id", "=", self.academic_year_id.id),
            ("state", "!=", "cancel"),
            ("id", "!=", self.id),
        ]

    def _check_roster_unique_condition(self):
        """Tell whether this roster is the only active one of its pair.

        :return: True when valid; never raises
        """
        self.ensure_one()
        if self.state == "cancel":
            return True
        criteria = self._get_duplicate_roster_criteria()
        return self.search_count(criteria) == 0

    @api.constrains("school_id", "academic_year_id", "state")
    def _check_roster_unique(self):
        """Reject a second active roster of one school and academic year.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_roster_unique_condition():
                error_message = (
                    _(
                        """
Context: Create or update a duty roster
Database ID: %s
Problem: This school already has a duty roster for this academic year
Solution: Cancel the other roster first or select another academic year
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        """Insert the automatic elements into the form view.

        :param view_arch: arch of the form view being built
        :return: the arch with the statusbar configured
        """
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        """Return the policy fields that guard the workflow buttons.

        :return: list of policy field names
        """
        res = super(SchoolDutyRoster, self)._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "reject_ok",
            "restart_approval_ok",
            "open_ok",
            "done_ok",
            "cancel_ok",
            "restart_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res
