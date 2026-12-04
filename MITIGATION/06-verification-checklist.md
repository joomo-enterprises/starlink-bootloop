# Verification checklist

**Label: OPERATIONAL CONTROL.** Evidence that the post-deadline sweep actually
happened, and that the estate is in the state you are about to report. Run it
once at the end of the sweep and keep the signed copy with the inventory.

## A. Inventory completeness

- [ ] Every terminal bought or deployed is listed, including spares, stored
      units, field kits and decommissioned-but-retained units.
- [ ] Every row has a serial, a site and a **named** owner.
- [ ] No row has an assumed firmware version; unreadable units say `unknown`.
- [ ] The physical count matches the row count, or the difference is explained.
- [ ] Store room, vehicles and event kits were checked in person.

## B. Terminal state

- [ ] Every terminal has an outcome: updated / unchanged / bootloop / no
      association / no power / not tested.
- [ ] Every "not tested" has a reason and a date to test it.
- [ ] Every unit on `2026.01.02.cr71031` that is working was **left alone**,
      not forced.
- [ ] No unit was power-cycled more than five times during triage.
- [ ] No unit was opened, reset or written with a third-party image.

## C. Evidence quality

- [ ] Version before and after is recorded with timestamps, not just "updated".
- [ ] Bootloop cases carry a cycle period and a video with a visible clock.
- [ ] Serial photographs exist for every unit with an open case.
- [ ] Injector and cable swaps are logged against the unit.
- [ ] Account/plan state was confirmed before any hardware conclusion.

## D. Monitoring and spares

- [ ] `scripts/check_fleet.py` runs clean, or every finding has an owner and a
      date.
- [ ] Backup and spares are within the 14/30-day contact rules.
- [ ] Every backup link has carried test traffic in the last 90 days.
- [ ] Every critical site has a pre-updated spare, or a documented accepted
      risk with a recovery time.
- [ ] Open support/RMA cases are recorded in the inventory with their age.

## E. Design gap

- [ ] Every site where Starlink is the only path is listed.
- [ ] For each, a second path has been costed, bought, or explicitly accepted
      as a residual risk.
- [ ] The residual risk statement names the recovery time, not just "RMA".

## Sign-off

| Field | Value |
|---|---|
| Sweep start / end | |
| Terminals in inventory | |
| Terminals tested | |
| Updated | |
| Unchanged (monitored) | |
| Bootloop | |
| No association / rejected | |
| No power / dead | |
| Open cases | |
| Spares deployed | |
| Performed by | |
| Reviewed by | |
| Date | |

The numbers must add up: `tested = updated + unchanged + bootloop + rejected +
dead`, and `inventory = tested + not tested`. If they do not, the sweep is not
finished and the report is not ready.
