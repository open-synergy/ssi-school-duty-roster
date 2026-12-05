# Edit Duty Roster

> **Module:** `ssi_school_duty_roster`\
> **Model:** `school_duty_roster`\
> **Menu:** School > Duty Roster > Duty Rosters\
> **Actor:** user in group _Duty Roster: User_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Access:** user in group _Duty Roster: User_.

## Flow

1. Open the **School > Duty Roster > Duty Rosters** menu.
2. Find and open the roster to edit.
3. Click the **Edit** button.
4. Change the required fields in the header or the **Duty Assignments** tab.
5. Click **Save**.

## Post-Condition

- The roster is updated with the new values.
- Duty assignment lines that were changed are validated against the roster period and
  the duty positions of the school.
