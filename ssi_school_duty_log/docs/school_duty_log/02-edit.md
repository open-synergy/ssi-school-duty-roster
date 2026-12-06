# Edit Duty Log

> **Module:** `ssi_school_duty_log`\
> **Model:** `school_duty_log`\
> **Menu:** School > Duty Roster > Daily Duties\
> **Actor:** user in group _Duty Log: User_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Access:** user in group _Duty Log: User_.

## Flow

1. Open the **School > Duty Roster > Daily Duties** menu.
2. Find and open the duty log to edit.
3. Click the **Edit** button.
4. Change the fields in the header, or write the **Duty Note** on the **Note** tab.
5. Click **Save**.

## Post-Condition

- The duty log is updated with the new values.
- The duty position is validated against the school of the duty log.
