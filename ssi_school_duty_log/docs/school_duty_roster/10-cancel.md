# Cancel Duty Roster

> **Module:** `ssi_school_duty_log`\
> **Extends:** ssi_school_duty_roster — model `school_duty_roster`, aksi `10-cancel`

## Additional Pre-Condition

- **Module:** `ssi_school_duty_log` is installed.

## Modified Flow

- Anchor: after Flow base step 6 (click **OK** on the confirmation dialog), the roster
  form keeps the **Daily Duties** smart button. Click it to see the duty logs of the
  roster and their new status.

## Additional Post-Condition

- The duty logs of the roster that are **Draft**, **Waiting for Approval** or
  **Rejected** change to **Cancelled**. Duty logs that are **Done** stay **Done**.
- Restarting the roster cancels its unfinished duty logs in the same way.
