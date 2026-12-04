# Already bricked: support and RMA path

**Label: OPERATIONAL CONTROL.** For terminals that will not associate and will
not update. At this point the failure is not a configuration problem. The unit
needs a support decision and, in most cases, a replacement.

"Bricked" is used here in the operational sense the record supports: **the
terminal cannot reach the constellation and cannot receive the update that
would let it reach the constellation.** It may still power on, light up and
even serve a status page. That does not make it recoverable.

## Confirm the class before you open a case

| Symptom | Recoverable? | Action |
|---|---|---|
| Boots, serves status, associates, passes traffic | Yes | Not a brick; check version and plan |
| Boots, serves status, never associates | Unlikely | Support case with status output; likely credential or provisioning rejection |
| Cycles, never serves status | No | Support case with cycle evidence; expect replacement |
| No power, no activity after a known-good supply | No | Support case; warranty or paid replacement |
| Associates but no traffic, account dormant | Yes | Reactivate the plan first, then retest |

Do not open an RMA for a unit you have not tested with a known-good injector
and cable, and an active plan. The first response to most cases is exactly that
test, and the case loses a week.

## What to have ready

- **Serial number** and hardware revision, photographed.
- **Proof of purchase or account binding.** Consumer units are usually tied to
  the account that activated them; business and mobility terminals may be tied
  to a contract or a reseller. Find that record before you need it.
- **The evidence package** from `03-bootloop-triage.md` — ten items, one page.
- **The site's criticality and the outage cost.** It determines whether you
  wait for warranty handling or buy a replacement today.
- **A photograph of the installation**, including the mount, cable run and
  connector. Support may ask whether the failure is install-related.

## Support path, generically

The vendor's internal handling is not published, so this is deliberately
process-level rather than a set of portal URLs:

1. **Open the case through the support channel attached to the account** —
   consumer app support, business support, or the mobility operator for
   maritime and aviation terminals. Use the channel that owns the account, not
   a general sales address.
2. **State the failure class in the first message**: "terminal cycles on a
   fixed period, never serves management interface, firmware 2026.01.02.cr71031,
   offline since before 17 November". A specific first message routes faster
   than "it doesn't work".
3. **Attach the evidence package** and the serial photograph.
4. **Ask two questions explicitly**: is this unit eligible for replacement, and
   is there any recovery procedure that does not require the unit to associate?
   The second answer is the one that decides whether to keep trying.
5. **Ask for the lead time in writing.** It sets the spare decision.
6. **Record the case number in the inventory row** so the terminal stops being
   invisible.

## RMA decision rules

| Situation | Decision |
|---|---|
| Critical site, unit is the only path | **Buy or deploy a spare now.** Do not wait for the RMA. Handle the RMA in parallel and keep the replacement as the new spare. |
| Critical site, second path exists | RMA first; the site is degraded, not down. Set a review date. |
| Non-critical site, unit in service | RMA; schedule the swap. |
| Spare in storage, never deployed | RMA if in warranty; otherwise write it off and replace it — an untested spare that will not associate has no value. |
| Fleet with several failures | Escalate as a fleet issue, not unit by unit. Serial ranges, purchase batches and hardware revisions are the useful data. |

## Spares strategy

The cheapest control in this bundle:

- **One pre-updated spare per critical site**, with its own known-good injector
  and cable, stored indoors, tested quarterly.
- **A spare is not a spare until it has associated and reported a version.**
  Record that version and date on the label.
- **Do not store a spare unpowered for years.** It becomes the exact population
  the deadline targeted. Put it on the test cadence in
  `05-fleet-inventory-and-monitoring.md`.
- **Budget the mount and cable**, not just the dish. A replacement that arrives
  without a mount is a replacement that waits.

## What not to claim

- Do not tell the business that the vendor "will fix it remotely". The record
  gives no such path.
- Do not promise a warranty outcome. Eligibility depends on the account, the
  purchase route and the vendor's assessment.
- Do not describe the unit as "hacked" or "compromised". This is an
  availability failure of a managed update, not an intrusion.

## Close-out

When the replacement arrives:

1. Record the new serial and version in the inventory.
2. Power the new unit with the known-good kit and confirm association before it
   goes to site.
3. Return or retire the failed unit per the case instructions; photograph the
   serial before it leaves your possession.
4. Update the site record so the next incident does not rediscover the same
   gap.
