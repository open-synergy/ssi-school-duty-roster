# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase (see ``test_ui_school_duty_log``).
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolDutyRoster(HttpSavepointCase):
    """Tour tests for the duty roster work instructions of this module."""

    @classmethod
    def setUpClass(cls):
        """Create one duty roster per tour.

        Each roster has a school of its own because a school can hold
        only one roster per academic year. ``base.user_admin`` is given
        the viewer group of this module so the smart button is rendered.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        cls.admin.write(
            {
                "groups_id": [
                    (
                        4,
                        cls.env.ref(
                            "ssi_school_duty_log.school_duty_log_validator_group"
                        ).id,
                    ),
                    (
                        4,
                        cls.env.ref("ssi_school_duty_log.school_duty_log_all_group").id,
                    ),
                ]
            }
        )
        cls.grade_type = cls.env["school_grade_type"].create(
            {"name": "Tour DL Roster Grade Type", "code": "/", "sequence": 10}
        )
        cls.year = cls.env["school_academic_year"].create(
            {
                "name": "Tour DL Roster Academic Year",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        cls.cancel_reason = (
            cls.env["base.cancel_reason"]
            .with_user(cls.admin)
            .create(
                {
                    "name": "Tour DL Cancel Reason",
                    "code": "TOURDLRCR",
                    "global_use": True,
                }
            )
        )

        # Pre-Condition of the approve delta: Waiting for Approval.
        cls.roster_approve = cls._create_roster("Roster Approve")
        cls._run_transition(cls.roster_approve, "action_confirm")

        # Pre-Condition of the cancel delta: Draft.
        cls.roster_cancel = cls._create_roster("Roster Cancel")

    @classmethod
    def _create_school(cls, label):
        """Create one school dedicated to a single tour.

        :param label: short scenario name, e.g. ``"Confirm"``
        :return: the new ``school`` record
        """
        return cls.env["school"].create(
            {
                "name": "Tour DL %s School" % label,
                "code": "/",
                "grade_type_id": cls.grade_type.id,
            }
        )

    @classmethod
    def _run_transition(cls, record, method):
        """Advance a fixture record through one workflow method.

        The policy fields guarding each button are computed against the
        state written by the previous transition, so the cache is dropped
        before every call.

        :param record: the record to advance
        :param method: name of the workflow method, e.g.
            ``"action_confirm"``
        """
        record.invalidate_cache()
        getattr(record.with_user(cls.admin), method)()
        record.invalidate_cache()

    @classmethod
    def _create_roster(cls, label):
        """Create one Draft roster dedicated to a single tour.

        :param label: short scenario name
        :return: the new ``school_duty_roster`` record, in Draft, whose
            school name is the key the tour uses to find its row
        """
        school = cls._create_school(label)
        position = cls.env["school_duty_position"].create(
            {
                "name": "Tour DL %s Position" % label,
                "code": "/",
                "school_id": school.id,
            }
        )
        employee = cls.env["hr.employee"].create(
            {"name": "Tour DL %s Employee" % label}
        )
        return (
            cls.env["school_duty_roster"]
            .with_user(cls.admin)
            .create(
                {
                    "school_id": school.id,
                    "academic_year_id": cls.year.id,
                    "date_start": "2026-07-01",
                    "date_end": "2027-06-30",
                    "user_id": cls.admin.id,
                    "line_ids": [
                        (
                            0,
                            0,
                            {
                                "position_id": position.id,
                                "employee_id": employee.id,
                                "daily_hours": 4,
                                "date_start": "2026-07-01",
                                "date_end": "2027-06-30",
                            },
                        ),
                    ],
                }
            )
        )

    def test_approve(self):
        """Run the approve tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_roster_approve",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_roster_cancel",
            login="admin",
        )
