# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 only SavepointCase prepares
# ``cls.env`` in ``setUpClass``, which is where every work instruction
# Pre-Condition below is built.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolDutyLog(HttpSavepointCase):
    """Tour tests for the ``school_duty_log`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the master data and one duty log per tour.

        ``base.user_admin`` is granted the viewer group explicitly so the
        gated menu is rendered, and every log gets an explicit
        ``user_id`` so the internal user record rule cannot hide it from
        the tour session.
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
            {"name": "Tour DL Grade Type", "code": "/", "sequence": 10}
        )

        # Pre-Condition 01-create.md: school, duty position and employee
        # exist and are picked from the dropdowns.
        school = cls._create_school("Create")
        cls.env["school_duty_position"].create(
            {"name": "Tour DL Create Position", "code": "/", "school_id": school.id}
        )
        cls.env["hr.employee"].create({"name": "Tour DL Create Employee"})

        # Pre-Condition 10-cancel.md: a global reason exists.
        cls.cancel_reason = (
            cls.env["base.cancel_reason"]
            .with_user(cls.admin)
            .create(
                {
                    "name": "Tour DL Cancel Reason",
                    "code": "TOURDLCR",
                    "global_use": True,
                }
            )
        )

        # Draft: 02-edit, 03-delete, 04-confirm, 10-cancel.
        cls.log_edit = cls._create_log("Edit")
        cls.log_delete = cls._create_log("Delete")
        cls.log_confirm = cls._create_log("Confirm")
        cls.log_cancel = cls._create_log("Cancel")

        # Waiting for Approval: 05-approve, 06-reject.
        cls.log_approve = cls._create_log("Approve")
        cls._run_transition(cls.log_approve, "action_confirm")
        cls.log_reject = cls._create_log("Reject")
        cls._run_transition(cls.log_reject, "action_confirm")

        # Rejected: 12-restart.
        cls.log_restart = cls._create_log("Restart")
        cls._run_transition(cls.log_restart, "action_confirm")
        cls._run_transition(cls.log_restart, "action_reject_approval")

        # 14-restart-approval.md: Waiting for Approval without an approval
        # template; the button is hidden while a template is assigned.
        cls.log_restart_approval = cls._create_log("Restart Approval")
        cls._run_transition(cls.log_restart_approval, "action_confirm")
        cls.log_restart_approval.sudo().write({"approval_template_id": False})
        cls.log_restart_approval.invalidate_cache()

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
    def _create_log(cls, label):
        """Create one Draft duty log dedicated to a single tour.

        :param label: short scenario name, e.g. ``"Confirm"``
        :return: the new ``school_duty_log`` record, in Draft, whose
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
            cls.env["school_duty_log"]
            .with_user(cls.admin)
            .create(
                {
                    "school_id": school.id,
                    "position_id": position.id,
                    "employee_id": employee.id,
                    "date": "2026-09-01",
                    "daily_hours": 4,
                    "user_id": cls.admin.id,
                }
            )
        )

    def test_create(self):
        """Run the create tour for ``school_duty_log``.

        IK: docs/school_duty_log/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour for ``school_duty_log``.

        IK: docs/school_duty_log/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour for ``school_duty_log``.

        IK: docs/school_duty_log/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_delete",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour for ``school_duty_log``.

        IK: docs/school_duty_log/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour for ``school_duty_log``.

        IK: docs/school_duty_log/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_approve",
            login="admin",
        )

    def test_reject(self):
        """Run the reject tour for ``school_duty_log``.

        IK: docs/school_duty_log/06-reject.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_reject",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour for ``school_duty_log``.

        IK: docs/school_duty_log/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour for ``school_duty_log``.

        IK: docs/school_duty_log/12-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_restart",
            login="admin",
        )

    def test_restart_approval(self):
        """Run the restart approval tour for ``school_duty_log``.

        IK: docs/school_duty_log/14-restart-approval.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_log_school_duty_log_restart_approval",
            login="admin",
        )
