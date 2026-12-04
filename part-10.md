---
title: "The Way Out: Power It On, Inventory It, and Never Trust One Path"
slug: starlink-part-10-the-way-out
topic: endpoints
part: 10
status: published
---

# Part 10 — The Way Out: Power It On, Inventory It, and Never Trust One Path

![The way out](images/part10-fix.jpg)

*The 17 November deadline has passed. Prevention is no longer available for
terminals that were offline. What remains is triage, recovery, replacement and
the design change that prevents the next deadline from being invisible.*

## The ladder, in order

There is no patch to apply. Starlink terminal firmware is closed. The
remediation is a sequence of operational controls, ordered by what stops the
bleeding fastest.

**1. Inventory every terminal, including the ones in storage.** Serial number,
site, owner, hardware revision, last observed firmware version and last contact
date. An organisation that cannot list its terminals cannot recover them.

**2. Power on and update what is still reachable.** For each online terminal,
confirm it is on a current build and passing traffic. Do not force a re-update on
a working terminal that reports 2026.01.02.cr71031; leave it alone until the
vendor's current guidance says otherwise.

**3. Verify, do not assume.** Record the software version after the update
window. "It rebooted" is not evidence that the new image is running. The app's
software-version field, captured with a timestamp, is the evidence.

**4. Triage the offline population.** Power each stored or idle terminal with a
known-good supply and cable, in a location with a clear sky view, and leave it
for a full association and update window. If it associates and updates, record
the version and return it to service. If it does not associate, treat it as a
replacement candidate rather than repeatedly power-cycling it.

**5. Separate bootloop from power fault.** A unit that cycles on a repeatable
period is a firmware/boot candidate. A unit that shows nothing is a power,
cable or hardware candidate. Swap injector and cable first; capture the cycle
period and the last known version; then open a support case.

**6. Use the RMA path early for critical sites.** A bricked terminal cannot be
fixed in the field. If the site is critical, order the replacement before the
diagnosis is complete, or hold a spare. RMA cycles are long.

**7. Hold a spare per critical site.** One pre-updated spare dish with a
known-good injector and cable converts a multi-week outage into a swap.

**8. Remove the single-path dependency.** Any second path — LTE, fibre,
microwave, a second satellite operator — removes the cliff. Where a second path
is impossible, document the residual risk and the recovery time explicitly.

**9. Monitor firmware version and link state.** A terminal that has not
contacted the constellation in 30 days has not updated. A version unchanged
across two update cycles is worth investigating. A backup link that has carried
no test traffic in 90 days is not a backup.

## The companion bundle

The download for this series is an operational package, not a patch:

- **Power-on and update checklist** — the physical and procedural steps, with
  the evidence to capture at each one.
- **Offline-dish recovery** — what to try, in what order, and when to stop.
- **Bootloop triage** — separating a firmware cycle from a power fault, and the
  data to collect for support.
- **RMA and support path** — what to have ready, what to ask for, and how to
  plan around the lead time.
- **Monitoring** — firmware version, last contact, link state and backup-link
  test traffic, with example checks.

Every file is an operational control against closed firmware. None of it
changes the code, and none of it can recover a terminal the constellation will
no longer accept.

## The design lesson

The forced-update model is correct for a constellation. The failure mode is the
price: the population that misses an update cannot be reached to fix it. The
durable defences are inventory, verification, spares and a second path — all
cheaper than the outage they prevent, and none of which the vendor can supply.

The deadline was a dated risk event; it is now a test of how well the estate was
documented. The terminals that were never inventoried are
the ones that will be discovered during an incident.

Power them on. Write down what they say. Then stop trusting a single path.

**Next: the documentation set — all ten parts and the operational recovery
bundle are in the download item below.**
