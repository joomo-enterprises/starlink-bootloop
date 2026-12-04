# Bootloop triage

**Label: HEURISTIC.** The tests below separate a firmware bootloop from a power,
cable or injector fault by behaviour. They are not vendor diagnostics and they
cannot see inside the terminal. Their job is to prevent wasted power-cycling and
to collect the evidence a support case needs.

## What a bootloop is, operationally

The terminal boots into an image that never reaches a working state, so the
bootloader retries the same slot. From outside, the terminal is a device that
powers up, draws current, shows repeatable activity, and never serves its
management interface or associates. The observer sees a cycle; the cause may be
any of the four mechanisms below, and the record does not choose between them.

| Mechanism (inferred) | What it would look like | Can the operator confirm it? |
|---|---|---|
| A/B fallback retries the failed slot | Repeatable cycle, no fallback | No |
| Corrupted write from power loss or brownout | Cycle begins after an interrupted update | Sometimes — from the timeline |
| Bootloader / application version mismatch | Cycle after an update that skipped a component | No |
| Hardware revision not initialised by the image | Cycle on one revision, not its neighbours | Partly — by comparing serials and revisions |

All four are plausible; none is confirmed. Say "bootloop consistent with a
failed update", not "the A/B slot is broken".

## First: is it a cycle at all?

1. **Power with a known-good injector and cable.** A failing injector can
   produce a restart that looks periodic.
2. **Observe for ten minutes.** Use a stopwatch, not memory.
3. **Record the interval between the start of each restart**, not the time
   between "it looks dead" moments.
4. **Photograph or film one full cycle.** A video with a clock in frame is the
   best evidence you can hand to support.

| Observation | Likely class | Next |
|---|---|---|
| Interval stable within a few seconds, repeats 3+ times | Firmware bootloop | Escalate; stop power-cycling |
| Interval varies widely, or activity stops entirely | Power path, injector or cable | Swap parts once; re-test |
| One boot, then a stable but unreachable device | Application hang or network rejection | Leave powered; check association |
| Device boots, serves status, never associates | Credential or provisioning rejection | Capture status; support case |
| No activity at all | No power, dead supply, dead unit | Meter the supply; then RMA path |

## Second: rule out the cheap causes

Before declaring a bootloop, confirm all of these:

- **Power**: the injector is the correct model for the terminal, the socket is
  live, and the supply is not shared with a load that switches on and off.
- **Cable**: ends are clean and fully seated, no kinks, no water in the
  connector, no corrosion. Swap the cable once.
- **Thermal**: the unit is not in direct sun at high ambient. A hot unit may
  restart; let it cool and retest.
- **Sky**: a clear view. A dish that cannot see the sky may retry forever
  without ever being a firmware fault.
- **Snow melt**: in cold weather the terminal may draw extra power at boot. A
  marginal supply fails exactly there.

## Third: timing against the update

The most useful fact is usually when the behaviour started.

- If the cycle began **during or immediately after an update**, a failed write
  or an image that does not initialise is the leading explanation.
- If the unit was **offline for months** and cycles on first power-on, treat it
  as a missed-update case as well as a hardware case; both point at
  replacement if it never associates.
- If the unit **worked for weeks on the same build** and then began cycling,
  suspect power, thermal or hardware before firmware.

## What not to do

- **Do not power-cycle repeatedly.** If the terminal is mid-write, each
  interruption makes a corrupted image more likely. Five cycles is enough
  evidence; more is damage.
- **Do not factory-reset or re-provision** a unit that never serves its
  management interface; the command cannot reach it, and on a unit that does
  serve it, a reset destroys the state you need for diagnosis.
- **Do not open the case.** There is no serviceable part inside, no header to
  attach, and opening it ends any warranty or replacement claim.
- **Do not apply a third-party image.** There is no supported local image and
  no recovery mode. An unsupported write converts a support case into a dead
  unit.

## Evidence package for support

Collect all of the following before opening the case:

1. Serial number and hardware revision (label photograph).
2. Site, install date, and whether the unit was in service, spare or storage.
3. Version last known to be running, with the date it was observed.
4. Date and time the cycle started, and what changed immediately before it
   (update, power event, move, weather).
5. Cycle period in seconds, from at least three intervals.
6. A video of one full cycle with a visible clock.
7. Injector and cable swapped (yes/no, which).
8. Account and plan state at the time of the test.
9. What the app shows, if anything: offline, searching, stowed, no device.
10. Number of power cycles performed, so support knows the unit's history.

A case with all ten is actionable. A case that says "dish is broken" restarts
the diagnosis at the vendor's convenience, which is the longest queue there is.
