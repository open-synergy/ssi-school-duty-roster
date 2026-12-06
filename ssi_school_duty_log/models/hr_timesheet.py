# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class HrTimesheet(models.Model):
    # Creates the missing duty logs once the attendance schedule of a
    # timesheet is built, because the working days of an employee are
    # known only from that schedule.
    _inherit = "hr.timesheet"

    def action_compute_schedule(self):
        """Create the duty logs after the schedule slots are built.

        For every timesheet, the open duty rosters with a line of the
        timesheet employee that overlaps the timesheet period create
        their missing duty logs. Slots that were removed by the rebuild
        never cancel an existing duty log.

        :return: the result of the original method
        """
        res = super(HrTimesheet, self).action_compute_schedule()
        for timesheet in self.sudo():
            timesheet._create_duty_log_from_schedule()
        return res

    def _create_duty_log_from_schedule(self):
        """Trigger the duty log creation of the rosters of this timesheet.

        :return: nothing
        """
        self.ensure_one()
        if not (self.employee_id and self.date_start and self.date_end):
            return
        lines = self.env["school_duty_roster_line"].search(
            [
                ("employee_id", "=", self.employee_id.id),
                ("is_vacant", "=", False),
                ("roster_id.state", "=", "open"),
                ("date_start", "<=", self.date_end),
                ("date_end", ">=", self.date_start),
            ]
        )
        for roster in lines.mapped("roster_id"):
            roster._create_duty_log()
