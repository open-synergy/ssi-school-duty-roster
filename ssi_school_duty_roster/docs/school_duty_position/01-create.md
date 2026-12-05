# Create Duty Position

> **Module:** `ssi_school_duty_roster`\
> **Model:** `school_duty_position`\
> **Menu:** School > Configuration > Duty Roster > Duty Positions\
> **Actor:** user in group _Configurator: Duty Position_\
> **Active:** `—` → active

## Pre-Condition

- **Data:** The school the position belongs to exists.
- **Access:** user in group _Configurator: Duty Position_.

## Flow

1. Open the **School > Configuration > Duty Roster > Duty Positions** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Enter the name of the duty position.
   - **Code** _(required)_: Enter a code, or leave **/** to generate it later. The code
     must be unique within the school; another school may use the same code.
   - **School** _(required)_: Select the school that owns the position.
4. Click **Save**.

## Post-Condition

- A new duty position is created and is active.
- Another position of the same school with the same code is rejected.
