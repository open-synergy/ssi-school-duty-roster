# Approve Duty Roster

> **Module:** `ssi_school_duty_log`\
> **Extends:** ssi_school_duty_roster — model `school_duty_roster`, aksi `05-approve`

## Additional Pre-Condition

- **Module:** `ssi_school_duty_log` is installed.
- **Data:** To get duty logs right away, the attendance schedule of the assigned
  employees exists (the timesheet of the period is built). Without it no duty log is
  created yet and the approval still works.

## Modified Flow

- Anchor: after Flow base step 4 (click **OK** on the confirmation dialog), the roster
  form shows a **Daily Duties** smart button with the number of duty logs of the roster.
  Click it to open the duty logs of the roster in the **Daily Duties** list.

## Additional Post-Condition

- When the roster opens, one duty log in **Draft** status is created for each assigned
  employee and each working day of the assignment line. A working day is a day with an
  attendance schedule of the employee inside the line period; two slots in one day count
  once. Vacant lines create nothing.
- Duty logs of days whose attendance schedule is built later are created automatically
  when the schedule is built. The creation never duplicates a duty log.
