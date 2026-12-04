# Offline-dish recovery

**Label: OPERATIONAL CONTROL.** The 17 November cutover has passed. This is the
post-deadline procedure for terminals that were stored, powered off, or idle as
a backup link, and therefore may have missed the mandatory update.

The distinction that matters: **a dish that was offline and can still associate
is recoverable. A dish whose credentials the constellation no longer accepts
is not recoverable from the customer side.**

## Population to sweep

| Population | Typical state | Priority |
|---|---|---|
| Spares in storage, never deployed | Powered off since purchase or last test | High — no owner, no monitoring |
| Backup links on critical sites | Powered on but idle, or powered off | **Highest** — the failure surfaces during an incident |
| Seasonal or event terminals | Stored for months between uses | High |
| Field and disaster kits | In cases, moved often, connectors stressed | Medium |
| Decommissioned-but-retained units | Forgotten | Low, unless a site still depends on it |

Sweep the highest-priority population first. A spare that never carried traffic
has no telemetry history; nothing will tell you it is stale.

## Recovery order

### 1. Establish the account context

A terminal is bound to an account and a plan. Confirm the plan is active before
diagnosing hardware: an unpaid or paused account produces a terminal that boots,
reports a version and passes no traffic, which looks like a fault and is not.
If the account was dormant, reactivate it first and allow the billing state to
settle before judging the dish.

### 2. Power with known-good parts

Use a known-good injector and cable. The installed cable on a stored unit has
often been coiled, crushed or exposed; a bent pin or water ingress is more
common than a firmware fault. Note what you swapped.

### 3. Give it a real association window

"Powered on for ten minutes" is not a test. The terminal must find the sky,
acquire GPS, scan, associate, be offered an update, download it, validate it
and reboot. With a clear view, allow **one hour minimum**, and prefer
**overnight**. Record the start and end times.

### 4. Watch, do not interrupt

A dish that is downloading or writing an image may look idle, may reboot once,
and may be slow. Removing power during that window is the single most damaging
thing an operator can do. If the unit is not cycling, leave it alone.

### 5. Classify the outcome

| Outcome | Class | Next step |
|---|---|---|
| Associates, updates, passes traffic | Recovered | Record version + timestamp; return to service or to storage with a test date |
| Associates, version unchanged after two windows | No update offered or staged | Keep powered; re-check in 24 h; log it as "monitored, not updated" |
| Associates, version readable, no traffic | Account or LAN | Fix the account, plan or router; the dish is healthy |
| Boots, never associates, management interface reachable | Credential or provisioning rejection | Collect the status output and open a support case (`04`) |
| Cycles on a fixed period, management interface never appears | Bootloop | `03-bootloop-triage.md` |
| No activity, no management interface | Power path or dead hardware | Swap injector and cable once; then `04` |

### 6. Decide when to stop

Stop and escalate when:

- two full association windows have passed with no association;
- the unit cycles more than five times;
- the unit has been powered for two hours with a clear sky and has never served
  a status page;
- the site is critical and the recovery is not certain — order the replacement
  in parallel. RMA cycles are long and a spare is cheaper than an outage.

Do not keep a suspect unit in service at a critical site "until it fails". A
terminal that will not update is a terminal that will fail at the worst moment.

## What recovery cannot do

- It cannot restore a credential the constellation no longer accepts.
- It cannot reflash a unit that never reaches its management interface.
- It cannot roll a bad build back; there is no user-accessible fallback image.
- It cannot make an unmonitored backup link trustworthy. That requires a test
  cadence (`05-fleet-inventory-and-monitoring.md`).

## Evidence to capture per unit

- serial, site, hardware revision;
- version before and after, with timestamps;
- association state and obstruction at the end of the window;
- boot count and uptime, if exposed;
- swap log (injector, cable, supply);
- photographs of label, sky view and status screen;
- outcome class from the table above.

Record the result even when it is "no change". A sweep with no negative results
is usually a sweep that did not look.
