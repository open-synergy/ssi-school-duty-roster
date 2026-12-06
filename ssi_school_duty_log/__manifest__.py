# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "School - Duty Log",
    "version": "14.0.1.0.0",
    "website": "https://simetri-sinergi.id",
    # pylint: disable=line-too-long
    "author": "PT. Simetri Sinergi Indonesia, OpenSynergy Indonesia, Odoo Community Association (OCA)",  # noqa: B950
    # pylint: enable=line-too-long
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "ssi_school_duty_roster",
        "ssi_transaction_confirm_mixin",
        "ssi_transaction_done_mixin",
        "ssi_transaction_cancel_mixin",
        "ssi_decorator",
        "ssi_timesheet_attendance",
        "web_tour",
    ],
    "data": [
        "security/ir_module_category_data.xml",
        "security/res_groups/school_duty_log.xml",
        "security/ir_model_access/school_duty_log.xml",
        "security/ir_rule/school_duty_log.xml",
        "ir_sequence/school_duty_log.xml",
        "sequence_template/school_duty_log.xml",
        "approval_template/school_duty_log.xml",
        "policy_template/school_duty_log.xml",
        "views/school_duty_log.xml",
        "views/school_duty_roster.xml",
        "views/assets.xml",
    ],
    "demo": [],
}
