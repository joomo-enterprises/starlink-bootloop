---
title: "13.6 Million Terminals, and the Ones Nobody Watches"
slug: starlink-part-02-thirteen-million-terminals-and-the-ones-nobody-watches
topic: endpoints
part: 2
status: published
---

# Part 2 — 13.6 Million Terminals, and the Ones Nobody Watches

![13.6 million terminals](images/part2-userbase.jpg)

*Starlink reports 13.6 million subscribers across 174 markets, served by 11,156
satellites as of October 2026. The population that matters for this failure is
not the consumer base. It is the idle, stored and backup terminals that generate
no telemetry and miss the update deadline.*

## The headline numbers

As of October 2026, Starlink reports **13.6 million subscribers across 174
markets**, with **11,156 satellites** in orbit. Those numbers describe a service
that moved from curiosity to infrastructure in under a decade.

For a security series, the interesting number is not the subscriber count. It
is the ratio between terminals that are **carrying traffic** and terminals that
are merely **deployed**. Every terminal that carries traffic is visible: it
holds a link, reports telemetry, upgrades on schedule and generates the alerts
that make an operations team act. Every terminal that does not carry traffic is
a blind spot.

## Five populations, one service

Starlink deployments fall into groups with very different operational
properties:

- **Consumer broadband.** The mass market. Always on, frequently used, updated
  automatically. Not the hard case.
- **Rural branch and small-site primary.** The dish is the only wide-area path.
  It carries traffic every day, so it is monitored by default.
- **Maritime and aviation.** Terminals are powered continuously and managed by
  a mobility operator. High value, high visibility, but dependent on the same
  firmware pipeline as everything else.
- **Disaster response and field operations.** Terminals are deployed fast,
  moved often, and frequently sit in storage between events.
- **Backup and failover links.** The dish is powered off, or powered on but
  idle, for months. It is supposed to work on the day the primary link fails.
  It is the last thing anyone checks.

The last two categories are the deadline's target population. A backup link
that never carries traffic produces no telemetry, so the operator does not
notice it is stale and Starlink cannot see it is stale. Both sides discover the
problem at the worst possible moment: when the primary path fails and the
backup is called into service.

## Why idle is different

An active terminal is continuously negotiating with the constellation. That
negotiation is how it learns about firmware, downloads it, validates it and
reboots into it. An idle terminal still has a link if it is powered, but it may
be behind a long update queue, or it may be powered off entirely.

A powered-off terminal is not merely a terminal with old software. It has **no
update channel at all**. When powered on, it must authenticate with whatever
credentials it was last issued. If the mandatory update changed those
credentials — the plausible mechanism behind the 17 November warning — it cannot
join, cannot download the update, and cannot fix itself: the update is delivered
over the service it was required to keep working.

That is the trap in one sentence.

## The economics that produced it

Consumer CPE economics reward simplicity. A dish is built to a price, shipped
in volume, and managed centrally because that is the only affordable way to
support millions of units. Redundancy costs money: a second boot slot with
guaranteed fallback, a hardware recovery mode, a console header, a local update
tool. At consumer scale, those are omitted.

The consequence is that the terminal's resilience is **operational rather than
technical**. It depends on the operator powering the unit, leaving it connected
long enough to update, and verifying the result. All of it is a checklist item.

## What the estate actually looks like

Most organisations cannot answer three basic questions about their Starlink
fleet:

1. How many terminals do we own, including spares in storage?
2. What firmware version is each one running?
3. When did each one last contact the constellation?

Without those answers, the 17 November deadline was not a manageable event. It
was a blind cutover. The organisations that came through it well were the ones
that already had a serial-number inventory and a named owner for each terminal.
The rest are finding out now, one site at a time, usually when a primary link
fails.

**Next: Part 3 — the only link that exists.**
