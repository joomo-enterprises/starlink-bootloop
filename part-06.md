---
title: "The Smaller Failures First: Brownouts, Boot Loops, and Silent Terminals"
slug: starlink-part-06-the-smaller-failures-first
topic: endpoints
part: 6
status: published
---

# Part 6 — The Smaller Failures First: Brownouts, Boot Loops, and Silent Terminals

![The smaller failures first](images/part6-failures.jpg)

*Most Starlink outages are ordinary: snow on the panel, a loose connector, a
failed PoE injector, a paused account. The bootloop matters because it looks
exactly like one of those ordinary faults until the usual fixes fail. Triage
has to separate the recoverable from the unrecoverable.*

## The ordinary faults

A terminal that stops passing traffic is usually not bricked:

- **Obstruction.** A new tree, building, mast or seasonal growth blocks the field
  of view. The app reports obstruction percentage and outage time.
- **Thermal shutdown.** In direct sun and high ambient temperature the terminal
  derates or stops transmitting, and recovers when it cools.
- **Cable and connector fault.** The dish cable is outdoors, flexes in wind and
  is a common point of water ingress or a bent pin.
- **PoE injector or power supply failure.** The terminal reboots, or never
  starts, because the power source cannot supply the surge current.
- **Router fault.** The dish is fine; the indoor router is not. The app may
  still reach the dish over the local network while client devices have no
  service.
- **Account or service state.** A paused plan, an unpaid bill or a regional
  restriction produces a terminal that is healthy and connected but not
  passing traffic.

Each of these has a diagnostic path that ends in a fix: clear the obstruction,
replace the cable, swap the injector, reboot the router, restore the plan.

## The firmware failures

Then there is the class that does not end in a field fix:

- **Update stalled.** The terminal downloads an image but never completes the
  write, usually because power was interrupted or the link dropped mid-transfer.
- **Validation failure.** The image is written but fails its integrity or
  signature check, so the bootloader refuses it.
- **Bootloop.** The image passes validation, the terminal reboots into it, and
  initialisation fails before the management interface comes up. The
  bootloader retries. The cycle repeats.
- **Credential rejection.** The terminal boots, but the constellation will not
  accept it because it missed a mandatory update window.

The first two can sometimes resolve after a clean power cycle with a stable
link; the last two cannot. A bootlooping terminal cannot
download the fix for its own bootloop, and a rejected terminal cannot reach the
network that would issue new credentials.

## Why triage is hard

From the outside, a bootloop and a dead power supply look similar. Both produce
a terminal that does not appear in the app. Both may show brief LED activity at
power-up. Both are "offline".

- A bootlooping unit powers up, draws current and cycles: LED or fan behaviour
  repeats on a period of tens of seconds to a few minutes.
- A failed injector usually produces no repeatable cycle at all.
- A cable fault may flap rather than cycle cleanly.
- A credential rejection produces a terminal that boots, reports a version, and
  fails at network association.

Getting this wrong is expensive. Repeatedly power-cycling a unit that is
mid-write can turn a recoverable update failure into a corrupted image.

## The diagnostic order

The field order that costs least and rules out most faults:

1. **Power.** Confirm the injector LED and the terminal's power draw. Swap in
   known-good injector and cable.
2. **Physical.** Check the panel for snow, ice, debris and damage. Confirm the
   connector is clean and fully seated.
3. **Local status.** If the terminal appears at all, record hardware version,
   software version, uptime and boot count before changing anything.
4. **Sky.** Check obstruction and signal statistics. A clear view is a
   prerequisite for any update or recovery attempt.
5. **Patience.** Leave it powered and connected for a full update window before
   concluding it is unrecoverable.
6. **Escalate.** If it cycles, or never appears, stop power-cycling and open a
   support case with the serial number, cycle period and last-seen version.

## The lesson

The small failures teach the wrong reflex: "power-cycle it and wait". That
reflex suits a router, not a terminal in a failed firmware write. The bootloop hides among ordinary faults, and the ordinary fixes do not
apply.

**Next: Part 7 — the update channel runs on the service it is supposed to fix.**
