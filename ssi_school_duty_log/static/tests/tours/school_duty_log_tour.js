// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_duty_log.school_duty_log_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared navigation block -- Flow 1 of every work instruction:
    // "Open the School > Duty Roster > Daily Duties menu."
    //
    // The Duty Roster section sits at level 2 and has children, so it is
    // rendered as a clickable <a class="dropdown-toggle" data-menu-xmlid>
    // by Menu.sections; the leaf is the third step.
    function openLogList() {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the School app",
                trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
            },
            {
                content: "Open the Duty Roster menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school_duty_roster.menu_duty_roster_root"]',
            },
            {
                content: "Open the Daily Duties menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school_duty_log.school_duty_log_menu_item"]',
            },
            {
                // Gate: wait for the TARGET action to be mounted, not just
                // for "some list view".
                content: "Daily Duties list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Daily Duties)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // Opens the row identified by the unique school name set by setUpClass.
    function openLogBySchool(schoolName) {
        return [
            {
                content: "Open the record",
                trigger: ".o_data_row:contains(" + schoolName + ") .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    }

    // Clicks a statusbar button, confirms the dialog and waits for the
    // status to reach the given state value.
    function clickAndConfirm(buttonName, label, stateValue, stateLabel) {
        return [
            {
                content: "Click the " + label + " button",
                trigger: ".o_statusbar_buttons button[name='" + buttonName + "']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is " + stateLabel,
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='" +
                    stateValue +
                    "'].btn-primary",
                extra_trigger: "body:not(:has(.modal))",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    }

    // Clicks the Cancel button (type="action": only the label is stable),
    // picks the reason in the wizard, confirms both dialogs and waits for
    // the Cancelled status.
    function cancelSteps(reasonName) {
        return [
            {
                content: "Click the Cancel button",
                trigger: ".o_statusbar_buttons button:contains(Cancel)",
                extra_trigger: ".o_form_view",
            },
            {
                // Gating on the cancel_reason_id widget rather than
                // ".o_form_view": the form behind the wizard would
                // satisfy the latter even if the wizard never opened.
                content: "Wizard is open",
                trigger: ".o_field_widget[name='cancel_reason_id']",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Select the cancellation reason",
                trigger:
                    ".o_field_widget[name='cancel_reason_id'] label:contains(" +
                    reasonName +
                    ")",
            },
            {
                content: "Confirm the wizard",
                trigger: ".modal-footer button[name='action_confirm']",
            },
            {
                content: "Confirm the stacked dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Cancelled",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                extra_trigger: "body:not(:has(.modal))",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    }

    // IK: docs/school_duty_log/01-create.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_create",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Daily Duties menu.
            openLogList(),
            [
                // Flow 2 -- Click the New button (14.0: "Create").
                {
                    content: "Click Create",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only.
                    },
                },
                // Flow 3 -- Fill in the header fields. Responsible is
                // filled automatically and is left as-is.
                {
                    content: "Fill in the School",
                    trigger: ".o_field_many2one[name='school_id'] input",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text Tour DL Create School",
                },
                {
                    content: "Pick the School from the dropdown",
                    trigger:
                        ".ui-autocomplete:visible .ui-menu-item a:contains(Tour DL Create School)",
                    in_modal: false,
                },
                {
                    content: "Fill in the Duty Position",
                    trigger: ".o_field_many2one[name='position_id'] input",
                    run: "text Tour DL Create Position",
                },
                {
                    content: "Pick the Duty Position from the dropdown",
                    trigger:
                        ".ui-autocomplete:visible .ui-menu-item a:contains(Tour DL Create Position)",
                    in_modal: false,
                },
                {
                    content: "Fill in the Employee",
                    trigger: ".o_field_many2one[name='employee_id'] input",
                    run: "text Tour DL Create Employee",
                },
                {
                    content: "Pick the Employee from the dropdown",
                    trigger:
                        ".ui-autocomplete:visible .ui-menu-item a:contains(Tour DL Create Employee)",
                    in_modal: false,
                },
                {
                    content: "Fill in the Date",
                    trigger: ".o_field_widget[name='date'] input",
                    run: "text 09/01/2026",
                },
                {
                    content: "Fill in the Daily Hours",
                    trigger: ".o_field_widget[name='daily_hours']",
                    run: "text 4",
                },
                // Flow 4 -- On the Note tab, write the Duty Note.
                {
                    content: "Open the Note tab",
                    trigger: ".o_notebook .nav-link:contains(Note)",
                    extra_trigger: ".o_form_view.o_form_editable",
                },
                {
                    content: "Write the Duty Note",
                    trigger: ".o_field_widget[name='note']",
                    run: "text Gate duty",
                },
                // Flow 5 -- Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                {
                    content: "Record is saved",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                // Post-Condition -- a new duty log is created in Draft.
                {
                    content: "Status is Draft",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_duty_log/02-edit.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_edit",
        {
            test: true,
            url: "/web",
        },
        [].concat(openLogList(), openLogBySchool("Tour DL Edit School"), [
            // Flow 3 -- Click the Edit button.
            {
                content: "Click the Edit button",
                trigger: ".o_form_button_edit:enabled",
                extra_trigger: ".o_form_view.o_form_readonly",
            },
            // Flow 4 -- Change the Daily Hours.
            {
                content: "Change the Daily Hours",
                trigger: ".o_field_widget[name='daily_hours']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text 6",
            },
            // Flow 5 -- Click Save.
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                // Post-Condition: the duty log is updated.
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_duty_log/03-delete.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_delete",
        {
            test: true,
            url: "/web",
        },
        [].concat(openLogList(), openLogBySchool("Tour DL Delete School"), [
            // Flow 3 -- Click Action > Delete.
            {
                content: "Open the Action menu",
                trigger: ".o_cp_action_menus button:contains(Action)",
                extra_trigger: ".o_form_view",
                run: function () {
                    this.$anchor[0].click();
                },
            },
            {
                content: "Click Delete",
                trigger: ".o_cp_action_menus .o_menu_item a",
                run: function () {
                    var $delete = $(".o_cp_action_menus .o_menu_item a").filter(
                        function () {
                            return $(this).text().trim() === "Delete";
                        }
                    );
                    $delete[0].click();
                },
            },
            // Flow 4 -- Click OK to confirm.
            {
                content: "Confirm deletion",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            // Post-Condition -- the duty log is removed. Go back to
            // the list explicitly.
            {
                content: "Click the list breadcrumb to return to the list",
                trigger: ".breadcrumb-item.o_back_button a:contains(Daily Duties)",
            },
            {
                content: "Back to the list",
                trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_duty_log/04-confirm.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_confirm",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            openLogList(),
            openLogBySchool("Tour DL Confirm School"),
            clickAndConfirm(
                "action_confirm",
                "Confirm",
                "confirm",
                "Waiting for Approval"
            )
        )
    );

    // IK: docs/school_duty_log/05-approve.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_approve",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            openLogList(),
            openLogBySchool("Tour DL Approve School"),
            clickAndConfirm("action_approve_approval", "Approve", "done", "Done")
        )
    );

    // IK: docs/school_duty_log/06-reject.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_reject",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            openLogList(),
            openLogBySchool("Tour DL Reject School"),
            clickAndConfirm("action_reject_approval", "Reject", "reject", "Rejected")
        )
    );

    // IK: docs/school_duty_log/12-restart.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_restart",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            openLogList(),
            openLogBySchool("Tour DL Restart School"),
            clickAndConfirm("action_restart", "Restart", "draft", "Draft")
        )
    );

    // IK: docs/school_duty_log/10-cancel.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_cancel",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            openLogList(),
            openLogBySchool("Tour DL Cancel School"),
            cancelSteps("Tour DL Cancel Reason")
        )
    );

    // IK: docs/school_duty_log/14-restart-approval.md
    tour.register(
        "ssi_school_duty_log_school_duty_log_restart_approval",
        {
            test: true,
            url: "/web",
        },
        [].concat(openLogList(), openLogBySchool("Tour DL Restart Approval School"), [
            // Flow 3 -- Click the Restart Approval Process button.
            {
                content: "Click the Restart Approval Process button",
                trigger:
                    ".o_statusbar_buttons button[name='action_reload_approval_template']",
                extra_trigger: ".o_form_view",
            },
            // Flow 4 -- Click OK on the confirmation dialog.
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            // Post-Condition -- the approval is rebuilt, so the log
            // stays Waiting for Approval and the button is hidden.
            {
                content: "Status is still Waiting for Approval",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='confirm'].btn-primary",
                extra_trigger:
                    "body:not(:has(.modal)) .o_statusbar_buttons:not(:has(button[name='action_reload_approval_template']:visible))",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );
});
