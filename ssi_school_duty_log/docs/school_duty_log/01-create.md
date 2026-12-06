# Create Duty Log

> **Module:** `ssi_school_duty_log`\
> **Model:** `school_duty_log`\
> **Menu:** School > Duty Roster > Daily Duties\
> **Actor:** user in group _Duty Log: User_\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** The school, the duty position of the school and the employee on duty exist.
- **Access:** user in group _Duty Log: User_.

## Flow

1. Open the **School > Duty Roster > Daily Duties** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the header fields:
   - **Responsible** _(required)_: Automatically filled with the current user. Change if
     needed.
   - **School** _(required)_: Select the school the duty is carried out for.
   - **Duty Position** _(required)_: Select a duty position of the school.
   - **Employee** _(required)_: Select the employee on duty.
   - **Date** _(required)_: Enter the duty day.
   - **Daily Hours**: Enter the teaching hours (JP) per day.
4. On the **Note** tab, write the **Duty Note**. The note is optional.
5. Click **Save**.

## Post-Condition

- A new duty log is created in **Draft** status, without a duty roster.
- Logs of an opened duty roster are not created here: they are created automatically
  (see **Approve Duty Roster**).
