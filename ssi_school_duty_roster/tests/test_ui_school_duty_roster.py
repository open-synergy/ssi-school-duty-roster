# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 only SavepointCase prepares
# ``cls.env`` in ``setUpClass``, which is where every work instruction
# Pre-Condition below is built.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolDutyRoster(HttpSavepointCase):
    """Tour tests for the ``school_duty_roster`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the master data and one roster per tour.

        ``base.user_admin`` belongs to the validator and the "All" data
        ownership groups of ``school_duty_roster``, so it can run every
        tour below and sees every fixture. Each roster still gets an
        explicit ``user_id`` so that the internal user record rule
        cannot hide it from the tour session. A school can hold only one
        roster per academic year, so each roster has a school of its own.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        cls.grade_type = cls.env["school_grade_type"].create(
            {"name": "Tour DR Grade Type", "code": "/", "sequence": 10}
        )
        cls.year = cls.env["school_academic_year"].create(
            {
                "name": "Tour DR Academic Year",
                "code": "/",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )

        # Pre-Condition 01-create.md: the school, the academic year, the
        # duty position of the school and the employee the tour picks
        # from the dropdowns already exist.
        cls.school_create = cls._create_school("Create")
        cls.env["school_duty_position"].create(
            {
                "name": "Tour DR Create Position",
                "code": "/",
                "school_id": cls.school_create.id,
            }
        )
        cls.env["hr.employee"].create({"name": "Tour DR Create Employee"})

        # Pre-Condition 10-cancel.md: a reason exists and is global, so
        # the wizard lists it whatever the demo data holds.
        cls.cancel_reason = (
            cls.env["base.cancel_reason"]
            .with_user(cls.admin)
            .create(
                {
                    "name": "Tour DR Cancel Reason",
                    "code": "TOURDRCR",
                    "global_use": True,
                }
            )
        )

        # Pre-Condition 02-edit.md and 03-delete.md: Draft.
        cls.roster_edit = cls._create_roster("Edit")
        cls.roster_delete = cls._create_roster("Delete")

        # Pre-Condition 04-confirm.md: Draft.
        cls.roster_confirm = cls._create_roster("Confirm")

        # Pre-Condition 05-approve.md and 06-reject.md: Waiting for
        # Approval, with ``admin`` among the active approvers.
        cls.roster_approve = cls._create_roster("Approve")
        cls._run_transition(cls.roster_approve, "action_confirm")
        cls.roster_reject = cls._create_roster("Reject")
        cls._run_transition(cls.roster_reject, "action_confirm")

        # Pre-Condition 09-finish.md: On Progress, reached by approving
        # a confirmed roster (the approval opens it automatically).
        cls.roster_finish = cls._create_roster("Finish")
        cls._run_transition(cls.roster_finish, "action_confirm")
        cls._run_transition(cls.roster_finish, "action_approve_approval")

        # Pre-Condition 10-cancel.md: Draft, one of the states the cancel
        # policy allows.
        cls.roster_cancel = cls._create_roster("Cancel")

        # Pre-Condition 12-restart.md: Rejected.
        cls.roster_restart = cls._create_roster("Restart")
        cls._run_transition(cls.roster_restart, "action_confirm")
        cls._run_transition(cls.roster_restart, "action_reject_approval")

        # Pre-Condition 14-restart-approval.md: Waiting for Approval with
        # no approval template. The button is hidden while the roster has
        # a template, so the template is cleared after the confirmation.
        cls.roster_restart_approval = cls._create_roster("Restart Approval")
        cls._run_transition(cls.roster_restart_approval, "action_confirm")
        cls.roster_restart_approval.sudo().write({"approval_template_id": False})
        cls.roster_restart_approval.invalidate_cache()

    @classmethod
    def _create_school(cls, label):
        """Create one school dedicated to a single tour.

        :param label: short scenario name, e.g. ``"Confirm"``
        :return: the new ``school`` record
        """
        return cls.env["school"].create(
            {
                "name": "Tour DR %s School" % label,
                "code": "/",
                "grade_type_id": cls.grade_type.id,
            }
        )

    @classmethod
    def _create_roster(cls, label):
        """Create one Draft roster dedicated to a single tour.

        :param label: short scenario name, e.g. ``"Confirm"``
        :return: the new ``school_duty_roster`` record, in Draft, whose
            school name is the key the tour uses to find its row
        """
        school = cls._create_school(label)
        position = cls.env["school_duty_position"].create(
            {
                "name": "Tour DR %s Position" % label,
                "code": "/",
                "school_id": school.id,
            }
        )
        employee = cls.env["hr.employee"].create(
            {"name": "Tour DR %s Employee" % label}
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

    @classmethod
    def _run_transition(cls, roster, method):
        """Advance a fixture roster through one workflow method.

        The policy fields guarding each button are computed from
        ``policy.template`` against the state written by the previous
        transition, so the cache is dropped before every call.

        :param roster: the ``school_duty_roster`` record to advance
        :param method: name of the workflow method, e.g.
            ``"action_confirm"``
        """
        roster.invalidate_cache()
        getattr(roster.with_user(cls.admin), method)()
        roster.invalidate_cache()

    def test_create(self):
        """Run the create tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_delete",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_approve",
            login="admin",
        )

    def test_reject(self):
        """Run the reject tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/06-reject.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_reject",
            login="admin",
        )

    def test_finish(self):
        """Run the finish tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/09-finish.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_finish",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/12-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_restart",
            login="admin",
        )

    def test_restart_approval(self):
        """Run the restart approval tour for ``school_duty_roster``.

        IK: docs/school_duty_roster/14-restart-approval.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_roster_restart_approval",
            login="admin",
        )
