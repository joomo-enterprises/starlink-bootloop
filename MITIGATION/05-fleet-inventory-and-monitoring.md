# Fleet inventory and firmware-version monitoring

**Label: OPERATIONAL CONTROL.** The core control for a closed fleet is a list
that includes the terminals nobody uses. Monitoring a dish you can see is easy;
the failure mode in this series is the dish nobody wrote down.

## Why this is the control

- The 17 November deadline applied to terminals that were **inactive**. Those
  are, by definition, the ones absent from dashboards.
- A bootlooping terminal emits no telemetry, so it disappears from
  monitoring at exactly the moment it needs attention.
- A backup link carries no traffic, so there is nothing to alert on until the
  primary fails.

Every other control in this bundle depends on the inventory being complete.

## Minimum inventory schema

One row per terminal, including spares, stored units and decommissioned units
still on site. The template in `scripts/fleet_inventory_template.csv` carries
these columns:

| Column | Why |
|---|---|
| `serial` | The only stable identifier; the RMA key |
| `site` | Where the unit is, not where it was bought |
| `owner` | A named person, not a team |
| `role` | primary / backup / spare / field / maritime / aviation |
| `hardware_rev` | Gen 3 spans revisions; the version string does not identify them |
| `firmware` | Last **observed** version, never assumed |
| `firmware_seen` | Date the version was observed |
| `last_contact` | Last date the terminal reached the constellation |
| `traffic` | Does it carry production traffic today? |
| `tested` | Last date it was powered and verified |
| `criticality` | What the site loses if this unit is down |
| `case` | Support / RMA case number, once opened |

Two fields do the most work: `last_contact` and `tested`. A terminal that has
not contacted the constellation in 30 days has not updated. A backup link that
has not been tested in 90 days is not a backup.

## How to read the version

- Read it from the terminal's own status surface (the app, or the local
  management interface while the unit is healthy) and **write down the date**.
- Record the **full** string, including the build suffix. `2026.01.02.cr71031`
  is the build named in the bootloop reports; a truncated version is not
  evidence.
- If the version cannot be read, record **unknown** and treat the unit as
  unverified. An assumed version is worse than a blank.
- A version unchanged across two update cycles is worth investigating: either
  the unit is not being offered updates, or it cannot take them.

## Monitoring rules that fit a closed fleet

| Rule | Threshold | Meaning |
|---|---|---|
| No contact | 30 days | Likely missed an update cycle; schedule a power-on test |
| No contact, backup role | 14 days | The link you cannot see is the one that fails |
| Version unchanged across two cycles | 2 cycles | Not updating; investigate |
| Backup link with no test traffic | 90 days | Not a backup; test it |
| Boot count rising without uptime rising | any | Cycle behaviour; triage it |
| Terminal absent from inventory | any | The finding, not the exception |

These are house thresholds, not vendor guidance. Tighten them for critical
sites; a hospital clinic or a fire station deserves a 7-day rule.

## Collecting the data

There is no agent to install and no API to poll at scale. Practical options:

1. **App-based spot checks** during any site visit. Cheap, slow, and better
   than nothing.
2. **Router-side evidence.** The indoor router's DHCP lease and traffic
   counters show whether the terminal is present and passing bytes, even when
   the dish's own status is unreachable.
3. **Management-plane polling where the terminal exposes a local status page**,
   from a host on the same LAN. Read-only, no credentials stored on the dish.
4. **Account-level terminal list**, where the account type provides one, as a
   cross-check against the physical inventory.
5. **Physical audit**, once a year, including the store room. This is the only
   method that finds the terminals nobody listed.

The script `scripts/check_fleet.py` validates a CSV against the house
thresholds and prints findings. It is read-only and makes no network calls.

## Running the checker

```
python3 scripts/check_fleet.py scripts/fleet_inventory_template.csv
```

It flags: unparseable or missing dates, contact older than 30 days, backup
roles older than 14 days, backup links untested for 90 days, unknown firmware,
and rows missing a serial or owner. Exit status is 0 when clean and 1 when
findings exist, so it can run from cron or a CI job.

## Review cadence

- **Weekly**: contact-age report for backup and spare units.
- **Monthly**: version distribution across the fleet; any unit on the bootloop
  build; open cases and their age.
- **Quarterly**: power-on test of every spare and stored unit, with the version
  recorded on the label.
- **Annually**: physical audit, including the store room and any site that
  changed hands.

## What monitoring cannot tell you

- Whether a silent unit is powered off, stored, or bricked. Only a physical
  test answers that.
- Whether a version is "good". There is no public changelog; the operator sees
  a string, not a release note.
- Whether the constellation will accept the unit tomorrow. The credential
  behaviour is the vendor's, not yours.

That is why the inventory is a control and not a dashboard: it tells you where
to put hands, not what the vendor will do next.
