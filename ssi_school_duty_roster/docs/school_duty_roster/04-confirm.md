# Confirm Duty Roster

> **Module:** `ssi_school_duty_roster`\
> **Model:** `school_duty_roster`\
> **Menu:** School > Duty Roster > Duty Rosters\
> **Actor:** user in group _Duty Roster: User_\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** School, **Academic Year**, **Date Start** and **Date End** are filled.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** user in group _Duty Roster: User_.

## Flow

1. Open the **School > Duty Roster > Duty Rosters** menu.
2. Open the roster to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Approval records are created for each approver level defined by the approval template.
