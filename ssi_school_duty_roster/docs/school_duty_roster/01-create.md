# Create Duty Roster

> **Module:** `ssi_school_duty_roster`\
> **Model:** `school_duty_roster`\
> **Menu:** School > Duty Roster > Duty Rosters\
> **Actor:** user in group _Duty Roster: User_\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** The school and the academic year the roster is made for exist.
- **Data:** The duty positions of the school exist (see **Create Duty Position**), and
  every employee that will be assigned exists.
- **Record:** The school has no other roster that is not cancelled for the same academic
  year.
- **Access:** user in group _Duty Roster: User_.

## Flow

1. Open the **School > Duty Roster > Duty Rosters** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the header fields:
   - **Responsible** _(required)_: Automatically filled with the current user. Change if
     needed.
   - **School** _(required)_: Select the school the roster is made for.
   - **Academic Year** _(required)_: Select the academic year. **Date Start** and **Date
     End** are filled from it.
   - **Date Start** _(required)_: First day of the roster period. Change if needed.
   - **Date End** _(required)_: Last day of the roster period. It cannot be earlier than
     **Date Start**.
4. On the **Duty Assignments** tab, click **Add a line**. Repeat the following steps as
   many times as needed:
   - **Duty Position** _(required)_: Select a duty position of the school.
   - **Employee**: Select the employee on duty. Leave empty and check **Vacant** when
     nobody is assigned yet.
   - **Vacant**: Check when the position has no employee. The employee is cleared.
   - **Daily Hours**: Enter the teaching hours (JP) per day.
   - **Duty Days per Week**: Enter the number of duty days per week, from 0 to 7.
   - **Date Start** _(required)_: Automatically filled from the roster. It must be
     inside the roster period.
   - **Date End** _(required)_: Automatically filled from the roster. It must be inside
     the roster period.
5. Click **Save**.

## Post-Condition

- A new duty roster is created in **Draft** status.
- Every line has an employee or is marked as vacant, its dates are inside the roster
  period, and its duty position belongs to the school of the roster.
