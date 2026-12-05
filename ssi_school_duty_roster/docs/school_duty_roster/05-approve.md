# Approve Duty Roster

> **Module:** `ssi_school_duty_roster`\
> **Model:** `school_duty_roster`\
> **Menu:** School > Duty Roster > Duty Rosters\
> **Actor:** approver on the pending approval level\
> **State:** `confirm` → `open`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` for this model grants `approve_ok` for state
  `confirm` to the actor's group.
- **Access:** User is registered as an approver on the approval level that is currently
  **pending**. When the template uses sequential approval, only the first unapproved
  level is pending.
- **Access:** User is in group _Duty Roster: Validator_ (the default approver group).

## Flow

1. Open the **School > Duty Roster > Duty Rosters** menu.
2. Open the roster to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- If all approval levels are fulfilled, the roster opens automatically and its status
  changes to **On Progress**. There is no separate start button.
- The document number is generated when the roster opens.
- If there are still pending approval levels, status remains **Waiting for Approval**
  and the next level becomes pending.
