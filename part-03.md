---
title: "The Only Link That Exists: Where Starlink Is the Whole Backhaul"
slug: starlink-part-03-the-only-link-that-exists
topic: endpoints
part: 3
status: published
---

# Part 3 — The Only Link That Exists: Where Starlink Is the Whole Backhaul

![The only link that exists](images/part3-uses.jpg)

*Starlink is rarely interesting as a faster consumer connection. It is
interesting where it is the only connection: remote sites, field teams,
maritime and aviation terminals, disaster response, and the backup path that
nobody tests.*

## The ordinary use

The common Starlink deployment is simple. A site has no fibre, no cable and no
usable fixed wireless. A dish is mounted with a clear view of the sky, a router
is installed, and the site gets broadband.

That is transformative for rural households and small businesses. It becomes a
security problem when the same link is the only path for something that matters.

## Where it is the only path

- **Remote and rural branch offices.** A mine, farm, research station or
  utility substation outside any fibre footprint. The dish is the WAN.
- **Pop-up and temporary sites.** Construction offices, events, emergency
  coordination, mobile clinics. The terminal arrives in a case and leaves in a
  case.
- **Maritime.** Vessels at sea have no terrestrial alternative. Starlink
  competes with GEO VSAT on latency and on price, and often wins.
- **Aviation.** In-flight connectivity is a growing market, with the terminal
  integrated into the aircraft or mounted in a radome.
- **Disaster response.** When terrestrial infrastructure is destroyed, satellite
  is what remains.
- **Cellular backhaul.** A small cell or Wi-Fi hotspot where running fibre to the
  tower is not economic. Starlink becomes the middle mile.
- **Primary and backup WAN for critical sites.** A hospital clinic, a fire
  station, a remote pump station. Sometimes the dish is primary; sometimes it is
  the failover path that is supposed to carry traffic when the fibre is cut.

Each of these has the same property: there is no second path, or the second
path is the thing that just failed.

## The backup-link problem

Backup links are the most dangerous deployment pattern because they are
designed to be invisible. The organisation buys the dish so that a fibre cut
does not isolate the site. Configured, tested once, then left alone. It may be
powered off, or on but carrying no traffic. Either way it
generates almost no operational signal.

This produces a failure mode that has nothing to do with radio engineering:

1. The primary link fails.
2. Routing switches to the backup.
3. The backup is stale, bricked, or on a firmware build that no longer
   authenticates.
4. The site is now down on **both** paths, and the monitoring that would have
   caught it was watching the primary.

The organisation believed it had resilience. It had a second device with no
verified state. The distinction only becomes visible during an incident.

## What rides on the link

Once Starlink is the only path, everything the site does rides on it:

- Payment terminals and point-of-sale systems.
- VoIP and emergency calling.
- Industrial control and SCADA gateways, often through a VPN.
- Cloud backups and directory synchronisation.

None of these care that the WAN is satellite; they care that it is up. A
bootlooping dish takes all of them down at once. A dish that missed the
credential cutover does the same more slowly: it looks fine until it is needed.

## Why the alternative is not obvious

Alternatives exist: LTE/5G where there is coverage, GEO VSAT where latency and
cost are acceptable, a second LEO provider where one serves the region. None is
a drop-in replacement for an installed, aimed, paid-for dish.

That is the commercial trap. Once installed, the switching cost is not just the
hardware: it is the mount, the cabling, the plan, the integration and the
operations knowledge. The single-vendor dependency is created by convenience,
not by a contract.

## The operational question

The question for every deployment in this list is not "is Starlink good?" It
usually is. The question is: **what happens to this site on the day the dish
does not boot?** If the answer is "we call support and wait", then the site has
a single point of failure with a multi-week recovery path.

Part 4 compares the alternatives honestly, including the cases where Starlink
loses.

**Next: Part 4 — faster than GEO, cheaper than fibre, and single-vendor by design.**
