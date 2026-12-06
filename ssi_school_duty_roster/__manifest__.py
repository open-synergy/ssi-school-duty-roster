# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "School - Duty Roster",
    "version": "14.0.1.0.4",
    "website": "https://simetri-sinergi.id",
    # pylint: disable=line-too-long
    "author": "PT. Simetri Sinergi Indonesia, OpenSynergy Indonesia, Odoo Community Association (OCA)",  # noqa: B950
    # pylint: enable=line-too-long
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "ssi_school",
        "hr",
        "ssi_master_data_mixin",
        "ssi_transaction_confirm_mixin",
        "ssi_transaction_open_mixin",
        "ssi_transaction_done_mixin",
        "ssi_transaction_cancel_mixin",
        "ssi_duration_mixin",
        "ssi_decorator",
        "web_tour",
    ],
    "data": [
        "security/ir_module_category_data.xml",
        "security/res_groups/school_duty_position.xml",
        "security/res_groups/school_duty_roster.xml",
        "security/ir_model_access/school_duty_position.xml",
        "security/ir_model_access/school_duty_roster.xml",
        "security/ir_rule/school_duty_roster.xml",
        "ir_sequence/school_duty_roster.xml",
        "sequence_template/school_duty_roster.xml",
        "approval_template/school_duty_roster.xml",
        "policy_template/school_duty_roster.xml",
        "menu.xml",
        "views/school_duty_position.xml",
        "views/school_duty_roster.xml",
        "views/assets.xml",
    ],
    "demo": [],
}
