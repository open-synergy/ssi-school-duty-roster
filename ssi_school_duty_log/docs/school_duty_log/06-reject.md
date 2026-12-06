# Reject Duty Log

> **Module:** `ssi_school_duty_log`\
> **Model:** `school_duty_log`\
> **Menu:** School > Duty Roster > Daily Duties\
> **Actor:** approver on the pending approval level\
> **State:** `confirm` → `reject`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for this model grants `reject_ok` for state
  `confirm` to the actor's group.
- **Access:** User is registered as an approver on the approval level that is currently
  pending.

## Flow

1. Open the **School > Duty Roster > Daily Duties** menu.
2. Open the duty log to reject.
3. Click the **Reject** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Rejected**.
