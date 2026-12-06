# Cancel Duty Log

> **Module:** `ssi_school_duty_log`\
> **Model:** `school_duty_log`\
> **Menu:** School > Duty Roster > Daily Duties\
> **Actor:** user in group _Duty Log: Validator_\
> **State:** `draft` | `confirm` | `reject` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Waiting for Approval** or **Rejected**. A **Done**
  duty log cannot be cancelled.
- **Config:** An active `policy.template` for this model grants `cancel_ok` for state
  `that` to the actor's group.
- **Data:** At least one cancellation reason exists.
- **Access:** user in group _Duty Log: Validator_.

## Flow

1. Open the **School > Duty Roster > Daily Duties** menu.
2. Open the duty log to cancel.
3. Click the **Cancel** button.
4. In the wizard that appears, select the **Cancellation Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**.
