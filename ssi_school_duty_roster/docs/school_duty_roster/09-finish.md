# Finish Duty Roster

> **Module:** `ssi_school_duty_roster`\
> **Model:** `school_duty_roster`\
> **Menu:** School > Duty Roster > Duty Rosters\
> **Actor:** user in group _Duty Roster: User_\
> **State:** `open` → `done`\
> **Requires:** `05-approve`

## Pre-Condition

- **Record:** Status is **On Progress**.
- **Config:** An active `policy.template` for this model grants `done_ok` for state
  `open` to the actor's group.
- **Access:** user in group _Duty Roster: User_.

## Flow

1. Open the **School > Duty Roster > Duty Rosters** menu.
2. Open the roster to finish.
3. Click the **Done** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Done**.
