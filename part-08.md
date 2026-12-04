---
title: "Version Sprawl Under a Closed Sky: 2026.01.02.cr71031 and the Builds You Cannot Audit"
slug: starlink-part-08-version-sprawl-under-a-closed-sky
topic: endpoints
part: 8
status: published
---

# Part 8 — Version Sprawl Under a Closed Sky: 2026.01.02.cr71031 and the Builds You Cannot Audit

![Version sprawl under a closed sky](images/part8-versions.jpg)

*In open-source infrastructure, version sprawl is visible: branches, tags,
changelogs and advisories. In a closed satellite fleet it is invisible. The
operator sees one build string in an app, if the dish is online, and has no way
to know what else is in the field.*

## One build string

The build at the centre of this series is **2026.01.02.cr71031**. Community
reports associate it with bootloops after update.

What is not documented is almost everything an operator would want:

- Which hardware revisions the build was intended for.
- What changed relative to the previous build.
- Whether the build was pulled or superseded.
- Whether the mandatory 17 November update is the same build or a different
  one.

The record leaves that question open: the bootloop build and the deadline update
may be the same event, or two the record merged. The terminal exposes no
changelog.

## Why closed firmware sprawls differently

Open-source projects sprawl through branches: stable, LTS, development,
backports. The sprawl is legible: you can list versions, read release notes and
decide what to run.

Closed consumer firmware sprawls through **deployment state**:

- Units ship with a factory image and update on first contact.
- Updates roll out in waves, so two identical dishes bought the same day can be
  on different builds for weeks.
- A unit that is offline misses waves entirely and may skip several
  intermediate versions when it returns.
- Hardware revisions within the same product name may need different images.
- The vendor can change the update target at any time, without a public
  advisory for each build.

The result is not one version but a **distribution** of versions, most
invisible to the operator. The only sample point is a terminal that is online
and willing to report its software version.

## The Gen 3 hardware family

"Gen 3" is a product generation, not a single hardware design. The family spans
revisions of the antenna panel, the modem board, the power injector and the
router. A firmware image that initialises one revision correctly can fail on
another if a component changed and the image did not account for it.

This is one of the four plausible bootloop mechanisms in the source record:
hardware variation the new firmware does not handle. It is also the hardest to
detect: the version string does not identify the hardware revision.

## You cannot pin, roll back or stage

Three normal fleet controls are absent:

- **Pin.** There is no supported way to keep a terminal on a known-good build.
  The operator does not control the update target.
- **Roll back.** There is no user-accessible fallback image. If a build is bad,
  the operator waits for the vendor to publish a replacement and hopes the
  terminal can still receive it.
- **Stage.** There is no test ring. Every terminal is in the production ring,
  whether it is a lab spare or a hospital's only WAN link.

This is the price of the managed model: the vendor gets a coherent fleet, the
operator gets no change control. For an organisation that treats the terminal as
critical infrastructure, that is a governance gap no internal process can close.

## What an operator can actually know

The achievable inventory is modest:

- Serial number and site for every terminal, including spares.
- Last observed software version, with the date it was observed.
- Last contact date, from the terminal's own status or the router's lease.
- Hardware version, if the local API exposes it.
- Whether the terminal is currently passing traffic.

It does tell you which terminals are stale, which have never been seen, and
which run a build associated with failures.

## The sprawl lesson

Version sprawl is usually framed as an open-source problem: too many branches,
too few maintainers. Here it is the opposite. One vendor, one update channel,
and still no usable version inventory, because the inventory depends on devices
being online and the vendor being transparent.

The operator cannot fix that. The operator can only measure it.

**Next: Part 9 — the deadline chain, from idle dish to brick.**
