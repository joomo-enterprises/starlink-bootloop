# Starlink Gen 3 bootloop — operational recovery bundle

**There is no OwlMan code patch in this folder.** Starlink terminal firmware is
closed: no source tree, no vendor diff, no local image, no reflash tool and no
console port. This bundle is a set of operator controls for the ten-part series
on firmware **2026.01.02.cr71031**, the bootloop reports that followed it, and
the **17 November** mandatory-update deadline for dishes that were inactive.

Read the labels before using anything here.

| Label | Meaning |
|---|---|
| **CLOSED FIRMWARE** | The terminal runs a vendor-controlled image. Nothing in this bundle replaces, patches or reflashes it. |
| **NO CODE PATCH** | There is no diff and no build to reproduce. Do not expect one, and do not apply a third-party image to a dish. |
| **OPERATIONAL CONTROL** | A checklist, procedure or inventory practice that reduces the chance of an unrepairable terminal. It does not fix the defect. |
| **HEURISTIC** | A test that distinguishes failure classes by behaviour (cycle period, association, last contact). Expect grey areas. |
| **DATED RISK EVENT** | The 17 November cutover has passed. Prevention is no longer available for terminals that were offline; only triage, recovery and replacement remain. |

## What the record establishes

- A specific build, **2026.01.02.cr71031**, is named in community reports of
  dish **bootloops** after update.
- Starlink issued a critical software update advisory: dishes that were
  **inactive must update by 17 November** or risk being **permanently
  bricked**.
- Starlink reports **13.6 million subscribers across 174 markets** and
  **11,156 satellites** in orbit as of October 2026.
- Corpus scoring: impact **5.76**, rank 17 of 26, **C=0** (no product
  coverage), uncovered 5.76, availability class.

What the record does **not** establish, and this bundle does not invent:

- what the mandatory update changed (certificate, key, protocol or other);
- how many terminals were affected;
- whether the bootloop build and the deadline update are the same firmware;
- whether a bricked unit can be recovered without replacement.

Treat every mechanism statement below as **inferred from field behaviour**, not
as a vendor statement.

## Files

| File | Purpose | Label |
|---|---|---|
| `01-power-on-update-checklist.md` | Bring a dish that was offline since before the deadline back safely, and capture evidence at each step | OPERATIONAL CONTROL |
| `02-offline-dish-recovery.md` | Ordered recovery for stored, idle and backup terminals; when to stop | OPERATIONAL CONTROL |
| `03-bootloop-triage.md` | Separate a firmware bootloop from a power, cable or injector fault | HEURISTIC |
| `04-bricked-dish-rma-support.md` | What to do when the dish is already unrecoverable: support case, RMA, spares | OPERATIONAL CONTROL |
| `05-fleet-inventory-and-monitoring.md` | Inventory schema, firmware-version and last-contact monitoring, backup-link testing | OPERATIONAL CONTROL |
| `06-verification-checklist.md` | Evidence to keep and the sign-off for a completed sweep | OPERATIONAL CONTROL |
| `scripts/fleet_inventory_template.csv` | Column set for the inventory, with one example row | OPERATIONAL CONTROL |
| `scripts/check_fleet.py` | Read-only CSV checker: stale contact, unknown build, untested backup link | HEURISTIC |
| `SHA256SUMS` | Hashes of every file in this bundle | — |

## Order of operations

1. **Inventory first** (`05`, `scripts/fleet_inventory_template.csv`). You
   cannot recover terminals you cannot list, and the ones that brick are the
   ones nobody wrote down.
2. **Power-on sweep** (`01`, `02`). One terminal at a time, known-good supply
   and cable, clear sky, full association window, evidence captured.
3. **Triage what does not come back** (`03`). Stop power-cycling a unit that
   repeats a cycle; record the period and the last known version.
4. **Escalate and replace** (`04`). For critical sites, order the replacement
   before the diagnosis is complete.
5. **Close the gap** (`05`, `06`). Monitoring for version and last contact,
   test traffic on backup links, a pre-updated spare per critical site, and a
   second path where one can be bought.
6. **Record the result** (`06`). The verification checklist is the only proof
   that the sweep happened.

## Boundaries

- **No exploit and no attack path.** This is an availability and operations
  failure, not an intrusion. Nothing here is an exploitation guide.
- **No vendor process invented.** Support and RMA steps are described
  generically because the vendor's internal handling is not published. Use the
  support channel attached to the account; do not quote this bundle as
  Starlink policy.
- **No promise of recovery.** A terminal the constellation will not accept, or
  one that loops before it serves its management interface, cannot be fixed
  from the customer side. The honest outcome for those units is replacement.
- **No claim beyond the record.** Where the series says inferred, this bundle
  keeps the label.
