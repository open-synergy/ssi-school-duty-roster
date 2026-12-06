// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_duty_log.school_duty_roster_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared navigation block -- Flow 1 of every work instruction:
    // "Open the School > Duty Roster > Duty Rosters menu."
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
                // for "some list view".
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

    // Opens the row identified by the unique school name set by setUpClass.
    function openRosterBySchool(schoolName) {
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

    // The smart button added by this module on the roster form. It shows
    // a count, so the label is matched, never the number.
    function smartButtonAssertion() {
        return {
            content: "The Daily Duties smart button is displayed",
            trigger:
                ".o_form_view .oe_button_box .oe_stat_button:contains(Daily Duties)",
            extra_trigger: "body:not(:has(.modal))",
            run: function () {
                // Assertion only.
            },
        };
    }

    // IK: docs/school_duty_roster/05-approve.md
    tour.register(
        "ssi_school_duty_log_school_duty_roster_approve",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Base Flow 1-2 -- open the menu and the roster.
            openRosterList(),
            openRosterBySchool("Tour DL Roster Approve School"),
            // Base Flow 3-4 -- Approve and confirm the dialog.
            clickAndConfirm(
                "action_approve_approval",
                "Approve",
                "open",
                "On Progress"
            ),
            // Modified Flow -- the Daily Duties smart button is shown.
            [smartButtonAssertion()]
        )
    );

    // IK: docs/school_duty_roster/10-cancel.md
    tour.register(
        "ssi_school_duty_log_school_duty_roster_cancel",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Base Flow 1-2 -- open the menu and the roster.
            openRosterList(),
            openRosterBySchool("Tour DL Roster Cancel School"),
            // Base Flow 3-6 -- Cancel through the reason wizard.
            cancelSteps("Tour DL Cancel Reason"),
            // Modified Flow -- the Daily Duties smart button is shown.
            [smartButtonAssertion()]
        )
    );
});
