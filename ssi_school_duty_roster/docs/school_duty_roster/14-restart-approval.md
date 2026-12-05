# Restart Approval Process - Duty Roster

> **Module:** `ssi_school_duty_roster`\
> **Model:** `school_duty_roster`\
> **Menu:** School > Duty Roster > Duty Rosters\
> **Actor:** user in group _Duty Roster: Validator_\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Record:** The roster has no approval template assigned (it got stuck without
  approvers). With the default approval template the button is hidden because every
  confirmed roster gets a template.
- **Config:** An active `policy.template` for this model grants `restart_approval_ok`
  for state `confirm` to the actor's group.
- **Access:** user in group _Duty Roster: Validator_.

## Flow

1. Open the **School > Duty Roster > Duty Rosters** menu.
2. Open the roster that is stuck waiting for approval.
3. Click the **Restart Approval Process** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- The approval records are rebuilt from the approval template that matches the roster.
- Status remains **Waiting for Approval**.
