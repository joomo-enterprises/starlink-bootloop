# Starlink Gen 3 — firmware 2026.01.02.cr71031, the bootloop, and the 17 November cliff

Ten-part OwlMan disclosure series on a managed consumer terminal whose firmware
produced bootloops in the field, and on the mandatory update deadline that
turned "offline" into "unrecoverable".

- **Impact:** 5.76 — rank 17 of 26; blast radius 10/10; product coverage
  **C=0**; uncovered 5.76; class **AVAIL** (availability).
- **Subject:** Starlink Gen 3 dish firmware **2026.01.02.cr71031**, named in
  community reports of bootloops after update.
- **Second fact, usually conflated with the first:** a Starlink critical
  software update advisory requiring inactive dishes to update by
  **17 November** or risk being **permanently bricked**.
- **Status:** closed firmware. **No patch, no diff, no build.** The remediation
  is operational: inventory, power-on, update, verify, triage, replace,
  diversify.
- **Series timeline:** the deadline has passed. The series treats it as a dated
  risk event and states what remains for dishes that were offline: recovery
  triage and, where that fails, replacement.
- **Scale:** 13.6 million subscribers across 174 markets, 11,156 satellites in
  orbit (October 2026, as carried in the record).

Series prefix **`starlink-part-`**. Topic is `endpoints`
(`6b05f6dcdb3012c767d50e74`), which also hosts the Chrome series, so the
download item carries the series prefix to prevent cross-linking.

## The series

| Part | Headline | Slug |
|---|---|---|
| 1 | A Dish With No Console Port: What Starlink Gen 3 Actually Is | `starlink-part-01-the-dish-that-depends-on-the-sky` |
| 2 | 13.6 Million Terminals, and the Ones Nobody Watches | `starlink-part-02-thirteen-million-terminals-and-the-ones-nobody-watches` |
| 3 | The Only Link That Exists: Where Starlink Is the Whole Backhaul | `starlink-part-03-the-only-link-that-exists` |
| 4 | Faster Than GEO, Cheaper Than Fibre — and Single-Vendor by Design | `starlink-part-04-faster-than-geo-cheaper-than-fibre` |
| 5 | Inside the Dish: A Phased Array With No Recovery Port | `starlink-part-05-inside-the-dish` |
| 6 | The Smaller Failures First: Brownouts, Boot Loops, and Silent Terminals | `starlink-part-06-the-smaller-failures-first` |
| 7 | The First and Most Fundamental Flaw: The Update Channel Runs on the Service It Fixes | `starlink-part-07-the-first-and-most-fundamental-flaw` |
| 8 | Version Sprawl Under a Closed Sky: 2026.01.02.cr71031 and the Builds You Cannot Audit | `starlink-part-08-version-sprawl-under-a-closed-sky` |
| 9 | The Deadline Chain: How an Idle Dish Becomes a Brick | `starlink-part-09-the-deadline-chain` |
| 10 | The Way Out: Power It On, Inventory It, and Never Trust One Path | `starlink-part-10-the-way-out` |

### Part 1 — A dish with no console port

A phased array, a modem and a managed image in a sealed case. You can read
version, uptime, obstruction and link state. You cannot choose a boot slot,
upload an image or open a shell. The service model is the product; the recovery
model is the gap.

### Part 2 — 13.6 million terminals

174 markets and 11,156 satellites, split into terminals that carry traffic and
terminals that are merely deployed. The second group generates no telemetry,
which is exactly the population a mandatory-update deadline targets.

### Part 3 — The only link that exists

Remote branches, pop-up sites, maritime, aviation, disaster response, cellular
backhaul and the backup WAN nobody tests. The backup-link pattern is the most
dangerous: it is designed to be invisible until the primary fails.

### Part 4 — Faster than GEO, cheaper than fibre

Fibre wins on quality, LTE on cost per gigabyte, GEO on maturity and SLA, other
LEO operators on choice where they serve. Starlink wins on time-to-install
anywhere with a view of the sky — and loses on being the only path.

### Part 5 — Inside the dish

Radio, GPS, modem, PoE and a layered firmware stack: application, platform
image, bootloader, flash. The bootloader is supposed to recover; the field
reports suggest the fallback does not always engage, and there is no console,
JTAG header, USB mode or published reflash tool.

### Part 6 — The smaller failures first

Obstruction, thermal shutdown, cable, injector, router, account state — all
ordinary, all fixable in the field. Then update stalls, validation failures,
bootloops and credential rejection, none of which end in a field fix. The
discriminator is behaviour, not a log line.

### Part 7 — The fundamental flaw

**Repair requires connectivity, and connectivity requires repair.** A
bootlooping dish cannot fetch the fix for its bootloop; a dish that missed the
credential cutover cannot download the update that would restore its
credentials. C=0: there is nothing to buy, only a checklist.

### Part 8 — Version sprawl under a closed sky

One build string in an app, if the dish is online. No changelog, no pin, no
rollback, no staging ring. The fleet is a distribution of builds, and the only
sample point is a terminal willing to report its version.

### Part 9 — The deadline chain

Two chains — the bootloop and the missed cutover — converge on the same place:
a terminal that cannot reach the constellation. The preventive window closed on
17 November; what remains is recovery triage, and the recovery path is narrower
than the prevention path was.

### Part 10 — The way out

Inventory, power on, verify, triage, RMA early, hold a spare, remove the
single-path dependency, monitor version and last contact. No patch to apply;
the download is a labelled operational bundle.

## Images

### Labeled heroes — `images/`

| File | Part |
|---|---|
| `part1-hero.jpg` | 1 — dish with no console port |
| `part2-userbase.jpg` | 2 — 13.6 million terminals |
| `part3-uses.jpg` | 3 — the only link |
| `part4-alternatives.jpg` | 4 — alternatives compared |
| `part5-internals.jpg` | 5 — inside the dish |
| `part6-failures.jpg` | 6 — smaller failures |
| `part7-fundamental.jpg` | 7 — the dependency loop |
| `part8-versions.jpg` | 8 — version distribution |
| `part9-chain.jpg` | 9 — two chains to brick |
| `part10-fix.jpg` | 10 — the ladder |
| `cover-banner.jpg` | series cover |

### Pure-graphics companions — `other_images/`

`part1.jpg` … `part10.jpg`, 1200×675, no text of any kind. Used as the
unlabeled second figure in each article.

### Generators

- `make-images.py` — labeled heroes plus cover (PIL, measured text, width
  guard).
- `make-other-images.py` — companions, deliberately imports no font and makes
  no text call.

## MITIGATION/

Closed firmware: there is no code patch. The bundle is labelled
**CLOSED FIRMWARE** / **NO CODE PATCH** / **OPERATIONAL CONTROL** /
**HEURISTIC** / **DATED RISK EVENT**.

| File | Purpose | Label |
|---|---|---|
| `README.md` | Labels, scope, facts, order of operations, boundaries | — |
| `01-power-on-update-checklist.md` | Power-on and update sweep for dishes offline before the deadline; per-terminal evidence | OPERATIONAL CONTROL |
| `02-offline-dish-recovery.md` | Ordered recovery for stored, idle and backup terminals; when to stop | OPERATIONAL CONTROL |
| `03-bootloop-triage.md` | Bootloop versus power/cable/injector fault; evidence package for support | HEURISTIC |
| `04-bricked-dish-rma-support.md` | Support case, RMA decision rules, spares, close-out | OPERATIONAL CONTROL |
| `05-fleet-inventory-and-monitoring.md` | Inventory schema, version and last-contact monitoring, test cadence | OPERATIONAL CONTROL |
| `06-verification-checklist.md` | Evidence and sign-off for the completed sweep | OPERATIONAL CONTROL |
| `scripts/fleet_inventory_template.csv` | Inventory column set with example rows | OPERATIONAL CONTROL |
| `scripts/check_fleet.py` | Read-only CSV checker: stale contact, untested backup, unknown build | HEURISTIC |
| `SHA256SUMS` | Hashes for every file above | — |

`check_fleet.py` was tested against the template with `--today 2026-12-05`:
3 rows, 2 on `2026.01.02.cr71031`, 1 unverified firmware, 2 stale contacts,
2 untested backup/spare units, exit status 1 (findings present).

## Publication notes

- Topic: `endpoints` (`6b05f6dcdb3012c767d50e74`); category 413; author
  **Site Admin**; user id `20662f7bd5163d58b8a8cc15`.
- Ingest: `build-ingest.py` emits one mongosh upsert per slug, two figures per
  article — labeled hero at the top (absolute
  `https://owlman.info/assets/img/starlink/<hero>`, empty alt), unlabeled
  companion immediately before the closing Next
  (`/assets/img/starlink/v1/partN.jpg`, empty alt, lazy).
- Hero filename map is explicit and per-part: `part1-hero`, `part2-userbase`,
  `part3-uses`, `part4-alternatives`, `part5-internals`, `part6-failures`,
  `part7-fundamental`, `part8-versions`, `part9-chain`, `part10-fix`.
- GitHub: **github.com/joomo-enterprises/starlink-bootloop** — `main`, release
  **v1.0.0** with `starlink-bootloop-documentation-set.zip`.
- Download item: `6b12d2c3b454e02b4df6d9e4` — kind `download`, slug
  `starlink-gen-3-bootloop-documentation-set`, series `starlink-part-`,
  topic slug `endpoints`, version v1.0.0, `author: "Site Admin"`, status
  `active`. Its `series` prefix is what keeps it off the Chrome articles in
  the same topic.
- Corpus source (internal archive, not published): the Starlink record in the
  `c2-c3-bugs` corpus, file `22-starlink-firmware-bootloop.md`.

## Verification record

Collected against the live site, Mongo and the release on **5 December 2026**:

- **10/10** canonical article URLs return **200** under
  `/article/endpoints/starlink-part-0N-*`.
- **2** `figure.article-fig` blocks per article (20 total): labelled hero first
  with an absolute `https://owlman.info/assets/img/starlink/` URL, unlabeled
  companion second with `/assets/img/starlink/v1/partN.jpg`.
- **21/21** images return 200 by real filename: 11 heroes and cover in the root,
  10 companions under `v1/`. No glob probes were used.
- **0** `/mnt/` paths and **0** donation markers on any of the ten articles.
- Exactly **one** `/downloads/item/` id per article —
  `6b12d2c3b454e02b4df6d9e4`, this series' own item; the Chrome item in the
  same topic is not shown.
- Sitemap: **251** URLs, all ten slugs present. Topic `/topic/endpoints`
  paginates over **2** pages and lists all ten parts. `/archive` returns 200.
- Item page `/downloads/item/6b12d2c3b454e02b4df6d9e4` returns 200 with
  `id="support"` and the coffee widget; the article foot carries none.
- Release asset `starlink-bootloop-documentation-set.zip` (23 entries) downloaded
  back and SHA-256 matched against the uploaded file; the asset size and hash
  are recorded on the release and in the download item.
- App log after the deploy: **0** CRITICAL and **0** Exception lines.
- `MITIGATION/scripts/check_fleet.py` verified against the template with
  `--today 2026-12-05`: 7 findings, exit 1; `sha256sum -c MITIGATION/SHA256SUMS`
  passes for all nine files.
