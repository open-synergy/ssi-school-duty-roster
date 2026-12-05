# Edit Duty Position

> **Module:** `ssi_school_duty_roster`\
> **Model:** `school_duty_position`\
> **Menu:** School > Configuration > Duty Roster > Duty Positions\
> **Actor:** user in group _Configurator: Duty Position_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The duty position exists.
- **Access:** user in group _Configurator: Duty Position_.

## Flow

1. Open the **School > Configuration > Duty Roster > Duty Positions** menu.
2. Find and open the duty position to edit.
3. Click the **Edit** button.
4. Change the **Name**, **Code** or **School**.
5. Click **Save**.

## Post-Condition

- The duty position is updated with the new values.
- The code is checked again against the other positions of the school.
