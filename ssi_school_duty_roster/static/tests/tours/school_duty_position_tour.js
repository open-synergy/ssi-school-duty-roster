// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_duty_roster.school_duty_position_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared navigation block -- Flow 1 of every school_duty_position work
    // instruction: "Open the School > Configuration > Duty Roster >
    // Duty Positions menu."
    //
    // The Duty Roster entry sits at level 3 and has children, so it is
    // rendered as a non-clickable dropdown header without a
    // data-menu-xmlid: the step goes straight from Configuration to the
    // leaf.
    function openPositionList() {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the School app",
                trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
            },
            {
                content: "Open the Configuration menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school.menu_school_configuration"]',
            },
            {
                content: "Open the Duty Positions menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school_duty_roster.school_duty_position_menu"]',
            },
            {
                // Gate: wait for the TARGET action to be mounted, not
                // just for "some list view".
                content: "Duty Positions list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Duty Positions)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // Opens the row identified by the unique position name.
    function openPositionByName(positionName) {
        return [
            {
                content: "Open the duty position",
                trigger:
                    ".o_data_row:contains(" + positionName + ") .o_data_cell:first",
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

    // IK: docs/school_duty_position/01-create.md
    tour.register(
        "ssi_school_duty_roster_school_duty_position_create",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the Duty Positions menu.
            openPositionList(),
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

                // Flow 3 -- Fill in Name, Code and School.
                {
                    content: "Fill in Name",
                    trigger: ".o_field_widget[name='name']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text Tour DP Create Position",
                },
                {
                    content: "Fill in Code",
                    trigger: ".o_field_widget[name='code']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text /",
                },
                {
                    content: "Fill in the School",
                    trigger: ".o_field_many2one[name='school_id'] input",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text Tour DP Create School",
                },
                {
                    content: "Pick the School from the dropdown",
                    trigger:
                        ".ui-autocomplete:visible .ui-menu-item a:contains(Tour DP Create School)",
                    in_modal: false,
                },

                // Flow 4 -- Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                {
                    // Post-Condition: the position is created.
                    content: "Record is saved",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_duty_position/02-edit.md
    tour.register(
        "ssi_school_duty_roster_school_duty_position_edit",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the Duty Positions menu.
            openPositionList(),
            // Flow 2 -- Find and open the duty position to edit.
            openPositionByName("Tour DP Edit Position"),
            [
                // Flow 3 -- Click the Edit button.
                {
                    content: "Click the Edit button",
                    trigger: ".o_form_button_edit:enabled",
                    extra_trigger: ".o_form_view.o_form_readonly",
                },

                // Flow 4 -- Change the Name.
                {
                    content: "Change the Name",
                    trigger: ".o_field_widget[name='name']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text Tour DP Edit Position Renamed",
                },

                // Flow 5 -- Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                {
                    // Post-Condition: the position is updated.
                    content: "Record is saved",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_duty_position/03-delete.md
    tour.register(
        "ssi_school_duty_roster_school_duty_position_delete",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // Flow 1 -- Open the Duty Positions menu.
            openPositionList(),
            // Flow 2 -- Open the duty position to delete.
            openPositionByName("Tour DP Delete Position"),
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

                // Post-Condition -- the position is removed. The form can
                // show the next record, so go back to the list explicitly.
                {
                    content: "Click the list breadcrumb to return to the list",
                    trigger:
                        ".breadcrumb-item.o_back_button a:contains(Duty Positions)",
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
});
