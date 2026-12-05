# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolDutyRoster(YamlTransactionCase):
    """Cover the school duty roster workflow, onchange and constraints."""

    def test_school_duty_roster(self):
        """Run the school duty roster scenarios."""
        self.run_yaml_scenario("test_data_school_duty_roster.yaml")
