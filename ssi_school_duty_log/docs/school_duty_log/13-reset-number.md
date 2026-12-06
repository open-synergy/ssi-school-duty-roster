# Reset Document Number - Duty Log

> **Module:** `ssi_school_duty_log`\
> **Model:** `school_duty_log`\
> **Menu:** School > Duty Roster > Daily Duties\
> **Actor:** user in group _Duty Log: Validator_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `sequence.template` exists for this model.
- **Config:** An active `policy.template` for this model grants `manual_number_ok` for
  state `draft` to the actor's group.
- **Access:** user in group _Duty Log: Validator_.

## Flow

1. Open the **School > Duty Roster > Daily Duties** menu.
2. Open the duty log whose document number will be reset.
3. Click the **Reset Document Number** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Document number returns to **/**.
- The duty log receives an automatic number when it is done, according to the sequence
  template configuration.
