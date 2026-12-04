# Power-on and update checklist

**Label: OPERATIONAL CONTROL.** For dishes that were powered off, stored or
idle before the 17 November cutover. The deadline has passed; this procedure
does not restore the missed update window. It establishes, safely and with
evidence, whether each terminal still associates and updates.

Work one terminal at a time. Do not batch the sweep: a failed unit left powered
in a loop tells you nothing, and a unit that is mid-write must not be disturbed.

## Before you touch the dish

| Check | Why | Evidence |
|---|---|---|
| Serial number recorded | The RMA case is opened with it | Photo of the label, or the account's terminal list |
| Last known firmware version | It tells you whether the unit is on 2026.01.02.cr71031 | App software-version field with a date |
| Last contact date | A terminal silent for 30+ days is a terminal that has not updated | Inventory row |
| Account and plan state | A paused or unpaid account looks exactly like a fault | Account portal |
| Known-good PoE injector and cable | Rules out the most common false alarm before the dish is blamed | Spare kit, labelled |
| Clear sky view | An obstructed dish cannot complete an update | Field of view check |

If the serial number is unknown and the label is unreadable, stop: photograph
the unit and the mount, and record the site and install date instead. An
unidentified terminal is an inventory problem before it is a recovery problem.

## Power-on sequence

1. **Connect the known-good injector and cable**, not the installed ones. Label
   the ones you removed with the site name; they are now suspects.
2. **Apply power and start a timer.** Note the time to the second.
3. **Watch for a repeatable pattern** for ten minutes:
   - LED or fan activity that repeats on a fixed period (tens of seconds to a
     few minutes) is a **cycle** — go to `03-bootloop-triage.md`;
   - a single boot then silence is a **power or hardware** path — swap the
     injector and cable once, then go to `04`;
   - no activity at all is a **power path** — check the supply and the socket
     before blaming the dish.
4. **Do not remove power during a firmware write.** If the dish is updating,
   the write window is the one moment where a power cut converts a recoverable
   update into a corrupted image. Leave it until the pattern is stable for at
   least fifteen minutes.
5. **Leave it for a full association and update window.** One hour is a
   practical minimum with a clear sky; overnight is better. Record the start
   and end time.
6. **Capture the result** in the inventory row: version, uptime, boot count,
   obstruction, association state, and the time observed.

## What "updated" looks like

| Observation | Meaning | Action |
|---|---|---|
| Version changed from the recorded value, link up, traffic passes | Update took | Record version + timestamp; return to service |
| Version unchanged after a full window, link up, traffic passes | Either no update was offered or it has not been staged | Leave powered and connected for a further window; record it; check again in 24 h |
| Version reads 2026.01.02.cr71031 and the dish works | The build in the bootloop reports is running | **Do not force a re-update.** Leave it alone and watch; forcing a write on a working unit is how a working unit becomes a case |
| Associates, version readable, no traffic | Account, plan or routing problem | Fix the account or the LAN path, not the dish |
| Never associates, management interface never appears | Credential rejection or bootloop | Stop; go to `03` and `04` |

## Stop conditions

Stop the sweep and escalate the unit when any of these is true:

- the cycle repeats more than five times with no change in period;
- the dish has been powered for two hours with a clear sky and has never
  served its management interface;
- the unit is hot to the touch, smells of ozone, or the injector clicks;
- the serial number cannot be established;
- the site is critical and the terminal is the only path — order the
  replacement now, in parallel with the diagnosis.

## Records to keep

- serial, site, hardware revision, version before and after;
- power-on time, observation window, cycle period if any;
- injector and cable swapped (yes/no, which ones);
- photographs of the label, the sky view and the app status screen;
- outcome: updated / unchanged / bootloop / no association / no power;
- who performed the check and when.

The verification checklist in `06-verification-checklist.md` is the sign-off for
the whole sweep; this file is the per-terminal record.
