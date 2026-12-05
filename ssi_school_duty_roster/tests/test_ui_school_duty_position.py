# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 only SavepointCase prepares
# ``cls.env`` in ``setUpClass``, which is where every work instruction
# Pre-Condition below is built.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolDutyPosition(HttpSavepointCase):
    """Tour tests for the ``school_duty_position`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Grant the configurator group and create the tour fixtures.

        The Duty Positions menu is gated by the configurator group,
        which has no members by default, so ``base.user_admin`` is added
        to it. Without it the tours die on their first step because the
        menu is never rendered.
        """
        super().setUpClass()
        cls.env.ref("ssi_school_duty_roster.school_duty_position_group").sudo().write(
            {"users": [(4, cls.env.ref("base.user_admin").id)]}
        )
        cls.grade_type = cls.env["school_grade_type"].create(
            {"name": "Tour DP Grade Type", "code": "/", "sequence": 10}
        )

        # Pre-Condition 01-create.md: the school the position belongs to
        # exists.
        cls.school_create = cls._create_school("Create")

        # Pre-Condition 02-edit.md and 03-delete.md: the position exists.
        cls.position_edit = cls._create_position("Edit")
        cls.position_delete = cls._create_position("Delete")

        # The delete tour goes back to the list through the breadcrumb, so
        # the list must hold more than one position.
        cls.position_other = cls._create_position("Other")

    @classmethod
    def _create_school(cls, label):
        """Create one school dedicated to a single tour.

        :param label: short scenario name, e.g. ``"Create"``
        :return: the new ``school`` record
        """
        return cls.env["school"].create(
            {
                "name": "Tour DP %s School" % label,
                "code": "/",
                "grade_type_id": cls.grade_type.id,
            }
        )

    @classmethod
    def _create_position(cls, label):
        """Create one duty position dedicated to a single tour.

        :param label: short scenario name, e.g. ``"Edit"``
        :return: the new ``school_duty_position`` record, whose name is
            the key the tour uses to find its row
        """
        school = cls._create_school("Position %s" % label)
        return cls.env["school_duty_position"].create(
            {
                "name": "Tour DP %s Position" % label,
                "code": "/",
                "school_id": school.id,
            }
        )

    def test_create(self):
        """Run the create tour for ``school_duty_position``.

        IK: docs/school_duty_position/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_position_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour for ``school_duty_position``.

        IK: docs/school_duty_position/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_position_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour for ``school_duty_position``.

        IK: docs/school_duty_position/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_school_duty_roster_school_duty_position_delete",
            login="admin",
        )
