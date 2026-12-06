# Restart Approval Process - Duty Log

> **Module:** `ssi_school_duty_log`\
> **Model:** `school_duty_log`\
> **Menu:** School > Duty Roster > Daily Duties\
> **Actor:** user in group _Duty Log: Validator_\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Record:** The duty log has no approval template assigned (it got stuck without
  approvers). With the default approval template the button is hidden because every
  confirmed duty log gets a template.
- **Config:** An active `policy.template` for this model grants `restart_approval_ok`
  for state `confirm` to the actor's group.
- **Access:** user in group _Duty Log: Validator_.

## Flow

1. Open the **School > Duty Roster > Daily Duties** menu.
2. Open the duty log that is stuck waiting for approval.
3. Click the **Restart Approval Process** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- The approval records are rebuilt from the approval template that matches the duty log.
- Status remains **Waiting for Approval**.
