# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolDutyLog(models.Model):
    """
    Represents one duty day of one employee. The duty officer confirms
    the day with a note and the validator approves it, like an approved
    time off request. Duty logs are normally created by an opened duty
    roster, one per assigned employee per working day, but a log can
    also be created by hand without any roster, for example for a
    replacement officer.
    """

    _name = "school_duty_log"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_confirm",
    ]
    _description = "School Duty Log"
    _order = "date desc, id desc"

    # Multiple approval attribute
    _approval_from_state = "draft"
    _approval_to_state = "done"
    _approval_state = "confirm"
    _after_approved_method = "action_done"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_done_button = False
    _automatically_insert_done_policy_fields = False
    _automatically_insert_multiple_approval_page = True

    # Attributes related to add element on form view automatically
    _statusbar_visible_label = "draft,confirm,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "done"

    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        ondelete="restrict",
        help="School unit the duty is carried out for.",
    )
    roster_id = fields.Many2one(
        string="# Duty Roster",
        comodel_name="school_duty_roster",
        readonly=True,
        ondelete="restrict",
        copy=False,
        help="Duty roster that created this log. Empty for a log that "
        "was created by hand.",
    )
    roster_line_id = fields.Many2one(
        string="Duty Roster Line",
        comodel_name="school_duty_roster_line",
        readonly=True,
        ondelete="restrict",
        copy=False,
        help="Assignment line of the duty roster this log comes from.",
    )
    position_id = fields.Many2one(
        string="Duty Position",
        comodel_name="school_duty_position",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        ondelete="restrict",
        help="Duty position of the school the employee is on duty for.",
    )
    employee_id = fields.Many2one(
        string="Employee",
        comodel_name="hr.employee",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        ondelete="restrict",
        help="Employee on duty on this day.",
    )
    date = fields.Date(
        string="Date",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Day of the duty.",
    )
    daily_hours = fields.Integer(
        string="Daily Hours",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Teaching hours (JP) per day",
    )
    note = fields.Text(
        string="Duty Note",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Remarks of the duty officer about this duty day. Optional "
        "when the log is confirmed.",
    )

    def _check_position_school_condition(self):
        """Tell whether the position belongs to the school of the log.

        :return: True when valid; never raises
        """
        self.ensure_one()
        return self.position_id.school_id == self.school_id

    @api.constrains("position_id", "school_id")
    def _check_position_school(self):
        """Reject a position that belongs to another school.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_position_school_condition():
                error_message = (
                    _(
                        """
Context: Create or update a duty log
Database ID: %s
Problem: The duty position belongs to another school
Solution: Select a duty position of the school of the duty log
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.model
    def _get_policy_field(self):
        """Return the policy fields that guard the workflow buttons.

        :return: list of policy field names
        """
        res = super(SchoolDutyLog, self)._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "reject_ok",
            "restart_approval_ok",
            "done_ok",
            "cancel_ok",
            "restart_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        """Insert the automatic elements into the form view.

        :param view_arch: arch of the form view being built
        :return: the arch with the statusbar configured
        """
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch
