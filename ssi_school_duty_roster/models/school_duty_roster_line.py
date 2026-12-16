# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SchoolDutyRosterLine(models.Model):
    """
    Detail line of a school duty roster. One line assigns one employee
    to one duty position of the school for a period inside the roster
    period, or marks the position as vacant when nobody is assigned.
    """

    _name = "school_duty_roster_line"
    _description = "School Duty Roster - Line"
    _order = "roster_id, position_id, id"

    roster_id = fields.Many2one(
        string="# Duty Roster",
        comodel_name="school_duty_roster",
        required=True,
        ondelete="cascade",
        help="Duty roster document that owns this line.",
    )
    position_id = fields.Many2one(
        string="Duty Position",
        comodel_name="school_duty_position",
        required=True,
        ondelete="restrict",
        help="Duty position of the school this line is assigned for.",
    )
    employee_id = fields.Many2one(
        string="Employee",
        comodel_name="hr.employee",
        ondelete="restrict",
        help="Employee on duty. Any employee may be assigned, teacher or "
        "not. Leave empty when the position is vacant.",
    )
    is_vacant = fields.Boolean(
        string="Vacant",
        help="Check when nobody is assigned to this position yet. The "
        "employee is cleared when this is checked.",
    )
    daily_hours = fields.Integer(
        string="Daily Hours",
        help="Teaching hours (JP) per day",
    )
    weekly_duty_days = fields.Integer(
        string="Duty Days per Week",
        default=0,
        help="Number of duty days of the employee per week on this "
        "line. Used to compute the weekly duty load (days x Daily "
        "Hours).",
    )
    date_start = fields.Date(
        string="Date Start",
        required=True,
        help="First day of the assignment. It must be inside the roster " "period.",
    )
    date_end = fields.Date(
        string="Date End",
        required=True,
        help="Last day of the assignment. It must be inside the roster " "period.",
    )
    notes = fields.Text(
        string="Notes",
        help="Free-form remarks about this assignment.",
    )

    @api.onchange("is_vacant")
    def onchange_employee_id(self):
        """Clear the employee when the position is marked as vacant."""
        if self.is_vacant:
            self.employee_id = False

    def _check_employee_condition(self):
        """Tell whether the line has an employee or is marked vacant.

        :return: True when valid; never raises
        """
        self.ensure_one()
        return bool(self.employee_id) or self.is_vacant

    @api.constrains("employee_id", "is_vacant")
    def _check_employee(self):
        """Reject a line without an employee that is not vacant.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_employee_condition():
                error_message = (
                    _(
                        """
Context: Create or update a duty roster line
Database ID: %s
Problem: The line has no employee and is not marked as vacant
Solution: Select an employee or check Vacant
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_weekly_duty_days_condition(self):
        """Tell whether the weekly duty days is between 0 and 7.

        :return: True when valid; never raises
        """
        self.ensure_one()
        return 0 <= self.weekly_duty_days <= 7

    @api.constrains("weekly_duty_days")
    def _check_weekly_duty_days(self):
        """Reject a weekly duty days value outside 0 to 7.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_weekly_duty_days_condition():
                error_message = (
                    _(
                        """
Context: Create or update a duty roster line
Database ID: %s
Problem: Duty Days per Week is outside the range 0 to 7
Solution: Set Duty Days per Week between 0 and 7
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_date_order_condition(self):
        """Tell whether the assignment ends on or after its start.

        :return: True when valid; never raises
        """
        self.ensure_one()
        if not self.date_start or not self.date_end:
            return True
        return self.date_start <= self.date_end

    @api.constrains("date_start", "date_end")
    def _check_date_order(self):
        """Reject a line whose end date is before its start date.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_date_order_condition():
                error_message = (
                    _(
                        """
Context: Create or update a duty roster line
Database ID: %s
Problem: Date End is earlier than Date Start
Solution: Set Date End on or after Date Start
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_date_in_period_condition(self):
        """Tell whether the assignment lies inside the roster period.

        :return: True when valid; never raises
        """
        self.ensure_one()
        roster = self.roster_id
        if not self.date_start or not self.date_end:
            return True
        if not roster.date_start or not roster.date_end:
            return True
        return self.date_start >= roster.date_start and self.date_end <= roster.date_end

    @api.constrains("date_start", "date_end", "roster_id")
    def _check_date_in_period(self):
        """Reject a line whose dates are outside the roster period.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_date_in_period_condition():
                error_message = (
                    _(
                        """
Context: Create or update a duty roster line
Database ID: %s
Problem: The assignment dates are outside the roster period
Solution: Set dates inside the period of the duty roster
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_position_school_condition(self):
        """Tell whether the position belongs to the school of the roster.

        :return: True when valid; never raises
        """
        self.ensure_one()
        return self.position_id.school_id == self.roster_id.school_id

    @api.constrains("position_id", "roster_id")
    def _check_position_school(self):
        """Reject a position that belongs to another school.

        :raises ValidationError: when the condition method returns False
        """
        for record in self.sudo():
            if not record._check_position_school_condition():
                error_message = (
                    _(
                        """
Context: Create or update a duty roster line
Database ID: %s
Problem: The duty position belongs to another school
Solution: Select a duty position of the school of the roster
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
