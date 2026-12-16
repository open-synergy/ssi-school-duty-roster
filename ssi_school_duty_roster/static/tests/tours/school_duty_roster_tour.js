// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_duty_roster.school_duty_roster_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared navigation block -- Flow 1 of every school_duty_roster work
    // instruction: "Open the School > Duty Roster > Duty Rosters menu."
    //
    // The Duty Roster section sits at level 2 and has children, so it is
    // rendered as a clickable <a class="dropdown-toggle" data-menu-xmlid>
    // by Menu.sections; the leaf is the third step.
    function openRosterList() {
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
                content: "Open the Duty Rosters menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school_duty_roster.school_duty_roster_menu_item"]',
            },
            {
                // Gate: wait for the TARGET action to be mounted, not just
                // for "some list view" -- the landing action of the app is
                // also a .o_list_view.
                content: "Duty Rosters list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Duty Rosters)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // Opens the row identified by the school name set by setUpClass.
    // Draft rosters share the placeholder number "/", so the unique
    // school name is the only stable row key.
    function openRosterBySchool(schoolName) {
        return [
            {
                content: "Open the duty roster",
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

    // IK: docs/school_duty_roster/01-create.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_create",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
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
                // filled automatically and the IK only asks to change it
                // "if needed". The period is filled from the Academic
                // Year and is left as-is.
                {
                    content: "Fill in the School",
                    trigger: ".o_field_many2one[name='school_id'] input",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text Tour DR Create School",
                },
                {
                    content: "Pick the School from the dropdown",
                    trigger:
                        ".ui-autocomplete:visible .ui-menu-item a:contains(Tour DR Create School)",
                    in_modal: false,
                },
                {
                    content: "Fill in the Academic Year",
                    trigger: ".o_field_many2one[name='academic_year_id'] input",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text Tour DR Academic Year",
                },
                {
                    content: "Pick the Academic Year from the dropdown",
                    trigger:
                        ".ui-autocomplete:visible .ui-menu-item a:contains(Tour DR Academic Year)",
                    in_modal: false,
                },

                // Flow 4 -- On the Duty Assignments tab, click Add a line
                // and fill in Duty Position and Employee. Dates are
                // filled from the roster.
                {
                    content: "Open the Duty Assignments tab",
                    trigger: ".o_notebook .nav-link:contains(Duty Assignments)",
                    extra_trigger: ".o_form_view.o_form_editable",
                },
                {
                    content: "Add an assignment line",
                    trigger:
                        ".o_field_x2many[name='line_ids'] .o_field_x2many_list_row_add a",
                },
                {
                    content: "Fill in the Duty Position",
                    trigger:
                        ".o_selected_row .o_field_many2one[name='position_id'] input",
                    run: "text Tour DR Create Position",
                },
                {
                    content: "Pick the Duty Position from the dropdown",
                    trigger:
                        ".ui-autocomplete:visible .ui-menu-item a:contains(Tour DR Create Position)",
                    in_modal: false,
                },
                {
                    content: "Fill in the Employee",
                    trigger:
                        ".o_selected_row .o_field_many2one[name='employee_id'] input",
                    run: "text Tour DR Create Employee",
                },
                {
                    content: "Pick the Employee from the dropdown",
                    trigger:
                        ".ui-autocomplete:visible .ui-menu-item a:contains(Tour DR Create Employee)",
                    in_modal: false,
                },
                {
                    content: "Fill in the Daily Hours",
                    trigger: ".o_selected_row .o_field_widget[name='daily_hours']",
                    run: "text 4",
                },
                {
                    content: "Fill in the Duty Days per Week",
                    trigger: ".o_selected_row .o_field_widget[name='weekly_duty_days']",
                    run: "text 3",
                },
                {
                    // Leaving the row commits the last cell; "press Tab"
                    // would open a new empty row and leave the form dirty.
                    content: "Open the Note tab to commit the line",
                    trigger: ".o_notebook .nav-link:contains(Note)",
                    extra_trigger: ".o_form_view.o_form_editable",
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

                // Post-Condition -- a new duty roster is created in Draft
                // status. The line validation is a value check and belongs
                // to the unit test.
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

    // IK: docs/school_duty_roster/02-edit.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_edit",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Find and open the roster to edit.
            openRosterBySchool("Tour DR Edit School"),
            [
                // Flow 3 -- Click the Edit button.
                {
                    content: "Click the Edit button",
                    trigger: ".o_form_button_edit:enabled",
                    extra_trigger: ".o_form_view.o_form_readonly",
                },

                // Flow 4 -- Change the Daily Hours on the Duty
                // Assignments tab.
                {
                    content: "Open the Duty Assignments tab",
                    trigger: ".o_notebook .nav-link:contains(Duty Assignments)",
                    extra_trigger: ".o_form_view.o_form_editable",
                },
                {
                    content: "Select the assignment line",
                    trigger:
                        ".o_field_x2many[name='line_ids'] .o_data_row:first .o_data_cell:first",
                },
                {
                    content: "Change the Daily Hours",
                    trigger: ".o_selected_row .o_field_widget[name='daily_hours']",
                    run: "text 6",
                },
                {
                    content: "Open the Note tab to commit the line",
                    trigger: ".o_notebook .nav-link:contains(Note)",
                    extra_trigger: ".o_form_view.o_form_editable",
                },

                // Flow 5 -- Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                {
                    // Post-Condition: the roster is updated.
                    content: "Record is saved",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_duty_roster/03-delete.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_delete",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Open the roster to delete.
            openRosterBySchool("Tour DR Delete School"),
            [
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

                // Post-Condition -- the roster is removed. The form can
                // show the next record, so go back to the list explicitly.
                {
                    content: "Click the list breadcrumb to return to the list",
                    trigger: ".breadcrumb-item.o_back_button a:contains(Duty Rosters)",
                },
                {
                    content: "Back to the list",
                    trigger: ".o_list_view",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_duty_roster/04-confirm.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_confirm",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Open the roster.
            openRosterBySchool("Tour DR Confirm School"),
            // Flow 3-4 -- Click the Confirm button, then OK on the dialog.
            // Post-Condition -- Waiting for Approval.
            clickAndConfirm(
                "action_confirm",
                "Confirm",
                "confirm",
                "Waiting for Approval"
            )
        )
    );

    // IK: docs/school_duty_roster/05-approve.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_approve",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Open the roster.
            openRosterBySchool("Tour DR Approve School"),
            // Flow 3-4 -- Click the Approve button, then OK on the dialog.
            // Post-Condition -- On Progress.
            clickAndConfirm("action_approve_approval", "Approve", "open", "On Progress")
        )
    );

    // IK: docs/school_duty_roster/06-reject.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_reject",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Open the roster.
            openRosterBySchool("Tour DR Reject School"),
            // Flow 3-4 -- Click the Reject button, then OK on the dialog.
            // Post-Condition -- Rejected.
            clickAndConfirm("action_reject_approval", "Reject", "reject", "Rejected")
        )
    );

    // IK: docs/school_duty_roster/09-finish.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_finish",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Open the roster.
            openRosterBySchool("Tour DR Finish School"),
            // Flow 3-4 -- Click the Done button, then OK on the dialog.
            // Post-Condition -- Done.
            clickAndConfirm("action_done", "Done", "done", "Done")
        )
    );

    // IK: docs/school_duty_roster/12-restart.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_restart",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Open the roster.
            openRosterBySchool("Tour DR Restart School"),
            // Flow 3-4 -- Click the Restart button, then OK on the dialog.
            // Post-Condition -- Draft.
            clickAndConfirm("action_restart", "Restart", "draft", "Draft")
        )
    );

    // IK: docs/school_duty_roster/10-cancel.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_cancel",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Open the roster to cancel.
            openRosterBySchool("Tour DR Cancel School"),
            [
                // Flow 3 -- Click the Cancel button. The button is
                // type="action", so its name= is resolved to a numeric
                // window action id at render time; the label is the only
                // stable handle.
                {
                    content: "Click the Cancel button",
                    trigger: ".o_statusbar_buttons button:contains(Cancel)",
                    extra_trigger: ".o_form_view",
                },
                {
                    // Wizard gate. In 14.0 an in-modal trigger must NOT be
                    // prefixed with ".modal". Gating on the
                    // cancel_reason_id widget rather than ".o_form_view"
                    // matters: the roster form behind the wizard would
                    // satisfy ".o_form_view" even if the wizard never
                    // opened.
                    content: "Wizard is open",
                    trigger: ".o_field_widget[name='cancel_reason_id']",
                    run: function () {
                        // Assertion only.
                    },
                },

                // Flow 4 -- In the wizard, select the Cancellation
                // Reason. The field is a radio, picked by its label.
                {
                    content: "Select the cancellation reason",
                    trigger:
                        ".o_field_widget[name='cancel_reason_id'] label:contains(Tour DR Cancel Reason)",
                },

                // Flow 5 -- Click Confirm.
                {
                    content: "Confirm the wizard",
                    trigger: ".modal-footer button[name='action_confirm']",
                },

                // Flow 6 -- Click OK on the confirmation dialog stacked
                // on top of the wizard.
                {
                    content: "Confirm the stacked dialog",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },

                // Post-Condition -- status changes to Cancelled.
                {
                    content: "Status is Cancelled",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_duty_roster/14-restart-approval.md
    tour.register(
        "ssi_school_duty_roster_school_duty_roster_restart_approval",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the School > Duty Roster > Duty Rosters menu.
            openRosterList(),
            // Flow 2 -- Open the roster that is stuck waiting for
            // approval.
            openRosterBySchool("Tour DR Restart Approval School"),
            [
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

                // Post-Condition -- the approval is rebuilt from the
                // matching template, so the roster keeps its Waiting for
                // Approval status and the button is hidden again because
                // the roster has a template now.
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
            ]
        )
    );
});
