---
title: "The Deadline Chain: How an Idle Dish Becomes a Brick"
slug: starlink-part-09-the-deadline-chain
topic: endpoints
part: 9
status: published
---

# Part 9 — The Deadline Chain: How an Idle Dish Becomes a Brick

![The deadline chain](images/part9-chain.jpg)

*Two chains lead to the same place. One is a firmware build that loops at boot.
The other is a terminal that was simply off when the constellation changed its
rules. Neither needs an attacker. Both end with a site that has no path.*

## Chain one: the bootloop

1. Firmware **2026.01.02.cr71031** is pushed to the terminal, or pulled on its
   update schedule.
2. The terminal reboots into the new image. Initialisation fails before the
   management interface and the radio link come up.
3. The bootloader retries the same slot. It fails again.
4. The terminal is unreachable: no management, no service, no telemetry.
5. Recovery requires a working fallback slot or physical replacement.

The critical property is step 4. Up to step 3 this is an ordinary failed
update. After step 4 the device has lost the only channel through which a fix
could arrive.

## Chain two: the deadline

1. The terminal is powered off, stored, or offline for an extended period.
2. The **17 November** cutover passes without the mandatory update.
3. The constellation stops accepting the terminal's credentials.
4. The terminal cannot download the update, because it cannot join the network.
5. It is now a brick that requires an RMA.

The deadline has passed. For terminals that were online and updated, the
chain stopped at step 1. For terminals that were offline, the question is
whether they can still associate. Some will; some will
not. The only way to know is to power the unit on, give it a clear view of the
sky and a stable supply, and watch for association.

## The timeline that matters

| When | What happens | Operator action |
|---|---|---|
| Before the update | Terminal healthy, on an older build | Inventory it; confirm power and sky view |
| Update window | Build is pushed; terminal reboots | Do not remove power during the write |
| Bootloop | Terminal cycles, never associates | Stop power-cycling; capture serial and symptoms |
| 17 November | Credential cutover | Nothing left to do for offline units but triage |
| After the deadline | Offline units may be rejected | Power-on test, then RMA if no association |

The window for preventive action closed on 17 November. What remains is
recovery triage, and the recovery path is much narrower than the prevention
path was.

## Blast radius

Per terminal, the loss is total: that site's connectivity and a hardware
replacement cycle. Per organisation, the loss is every site where Starlink was
the only path — remote offices, field teams, maritime and aviation terminals,
disaster response, and backup links.

The backup-link case is the most dangerous because of **delayed discovery**.
The organisation does not notice the loss when it happens, because the backup
was not carrying traffic. It notices when the primary fails and the failover
does not work. At that moment both paths are down, and the incident is an
outage with a multi-week recovery path.

## Why the chains converge

Both chains end in the same place because both remove the same thing: the
terminal's ability to reach the constellation. In chain one, the software never
gets far enough to use the link. In chain two, the link refuses the terminal's
credentials.

That convergence is what makes the failure mode a **bricking** mode rather than
an outage. An outage ends when the path is restored. A brick ends when the
hardware is replaced.

## The human chain

A third chain turns a device failure into an organisational one:

1. The terminal is purchased for resilience and installed.
2. It works, so it is removed from the project list.
3. It is powered off, or left idle, and stops generating any signal.
4. The person who installed it leaves or forgets the serial number.
5. The deadline passes unobserved.
6. The failure is discovered during an incident, by someone who did not know
   the terminal existed.

No firmware fix addresses this chain. It is closed by an inventory, a named
owner and a recurring check — the operational controls in the companion
bundle.

**Next: Part 10 — the way out, after the deadline.**
