# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolDutyLog(YamlTransactionCase):
    """Cover the duty log creation, workflow, cascade and access."""

    def test_school_duty_log(self):
        """Run the school duty log scenarios."""
        self.run_yaml_scenario("test_data_school_duty_log.yaml")
