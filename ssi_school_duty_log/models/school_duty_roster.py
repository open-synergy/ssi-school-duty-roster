# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolDutyRoster(models.Model):
    # Adds the duty logs that follow the roster: one log per employee
    # per working day is created when the roster opens or when the
    # attendance schedule of an employee is built, and the unfinished
    # logs are cancelled when the roster is cancelled or restarted.
    _inherit = "school_duty_roster"

    duty_log_ids = fields.One2many(
        string="Duty Logs",
        comodel_name="school_duty_log",
        inverse_name="roster_id",
        readonly=True,
        help="Daily duty logs created from the assignments of this roster.",
    )
    duty_log_count = fields.Integer(
        string="Duty Log Count",
        compute="_compute_duty_log_count",
        help="Number of daily duty logs of this roster.",
    )

    @api.depends("duty_log_ids")
    def _compute_duty_log_count(self):
        """Count the duty logs of each roster."""
        for record in self:
            record.duty_log_count = len(record.duty_log_ids)

    def _get_duty_dates(self, line):
        """Return the working days of one assignment line.

        Extension point: a working day is a distinct ``date`` of the
        attendance schedule of the employee inside the line period, so
        two slots in one day count once and a day without a slot is
        skipped.

        :param line: ``school_duty_roster_line`` of this roster
        :return: set of ``date`` values
        """
        self.ensure_one()
        schedules = (
            self.env["hr.timesheet_attendance_schedule"]
            .sudo()
            .search(
                [
                    ("employee_id", "=", line.employee_id.id),
                    ("date", ">=", line.date_start),
                    ("date", "<=", line.date_end),
                ]
            )
        )
        return set(schedules.mapped("date"))

    def _prepare_duty_log_vals(self, line, date):
        """Build the values of the duty log of one line and one day.

        Extension point.

        :param line: ``school_duty_roster_line`` of this roster
        :param date: the duty day
        :return: dict of values for ``school_duty_log``
        """
        self.ensure_one()
        return {
            "roster_id": self.id,
            "roster_line_id": line.id,
            "school_id": self.school_id.id,
            "position_id": line.position_id.id,
            "employee_id": line.employee_id.id,
            "date": date,
            "daily_hours": line.daily_hours,
            "user_id": line.employee_id.user_id.id or self.user_id.id,
        }

    def _create_duty_log(self):
        """Create the missing duty logs of this roster.

        Idempotent: a line and a day that already have a log that is not
        cancelled are skipped, so the method can be called again each
        time a new attendance schedule is built. Vacant lines and lines
        without an employee create nothing.

        :return: nothing
        """
        self.ensure_one()
        roster = self.sudo()
        duty_log = self.env["school_duty_log"].sudo()
        for line in roster.line_ids.filtered(
            lambda x: x.employee_id and not x.is_vacant
        ):
            done_dates = set(
                duty_log.search(
                    [
                        ("roster_line_id", "=", line.id),
                        ("state", "!=", "cancel"),
                    ]
                ).mapped("date")
            )
            for date in sorted(roster._get_duty_dates(line) - done_dates):
                duty_log.create(roster._prepare_duty_log_vals(line, date))

    @ssi_decorator.post_open_action()
    def _50_create_duty_log(self):
        """Create the duty logs of the roster that has just opened.

        Post-open hook: employees whose attendance schedule is not built
        yet get their logs later, when the schedule is built.

        :return: nothing
        """
        self.ensure_one()
        self._create_duty_log()

    def _cancel_duty_log(self):
        """Cancel the duty logs that are not finished.

        Logs that are draft, waiting for approval or rejected are
        cancelled; done and cancelled logs are left as they are.

        :return: nothing
        """
        self.ensure_one()
        duty_logs = self.sudo().duty_log_ids.filtered(
            lambda x: x.state in ("draft", "confirm", "reject")
        )
        duty_logs.with_context(bypass_policy_check=True).action_cancel()

    @ssi_decorator.post_cancel_action()
    def _50_cancel_duty_log(self):
        """Cancel the unfinished duty logs of the cancelled roster.

        :return: nothing
        """
        self.ensure_one()
        self._cancel_duty_log()

    @ssi_decorator.post_restart_action()
    def _50_restart_cancel_duty_log(self):
        """Cancel the unfinished duty logs of the restarted roster.

        :return: nothing
        """
        self.ensure_one()
        self._cancel_duty_log()
