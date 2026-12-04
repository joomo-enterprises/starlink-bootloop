---
title: "Faster Than GEO, Cheaper Than Fibre — and Single-Vendor by Design"
slug: starlink-part-04-faster-than-geo-cheaper-than-fibre
topic: endpoints
part: 4
status: published
---

# Part 4 — Faster Than GEO, Cheaper Than Fibre — and Single-Vendor by Design

![Faster than GEO, cheaper than fibre](images/part4-alternatives.jpg)

*Starlink's real advantage is not raw speed. It is that a dish can be installed
in an afternoon, anywhere with a view of the sky, at consumer prices. Fibre,
LTE/5G, GEO VSAT and the other LEO operators each beat it somewhere — and the
comparison explains why so many sites have no second path.*

## Fibre

Fibre is the correct answer wherever it exists. It offers far more capacity,
lower and more predictable latency, no weather fade, no shared satellite cell,
and a service life measured in decades.

The limitation is geography and time. Trenching to a remote site can cost more
than every other option combined, and it can take months or years. Starlink
wins precisely where the economics of fibre fail: low-density locations,
temporary sites and places where the civil works are impossible. It does not
beat fibre on quality. It beats it on availability.

## LTE and 5G

Mobile broadband is cheaper per gigabyte and lower-latency than satellite when
there is a usable signal. A 5G modem, an external antenna and a data plan are a
well-understood deployment, and the equipment is not vendor-locked to a single
satellite operator.

The catch is coverage. Rural and remote sites frequently sit outside a cell
edge, or inside a cell that is congested at exactly the hour the site needs
bandwidth. A mobile network also depends on terrestrial backhaul; when that
backhaul is cut by the same event that took out the site's fibre, LTE is not a
diversified path. Starlink's independence from terrestrial infrastructure is
its main advantage over cellular.

## GEO VSAT

Geostationary VSAT has decades of operational maturity, wide coverage and
stable links. Enterprise terminals come with professional installation,
service-level agreements and support models that a consumer dish does not.

The cost is physics. A GEO satellite sits roughly 35,786 km above the equator,
so every packet takes a quarter-second each way before any terrestrial
processing. Interactive applications — voice, video calls, remote desktop,
some industrial protocols — suffer. GEO also needs a mechanically aimed dish
and, in many regions, expensive capacity. Starlink's low orbit cuts latency to
a level that feels like terrestrial broadband, which is why it displaced GEO
on many maritime and rural deployments.

## Other LEO operators

The low-orbit market is no longer a single company. OneWeb offers enterprise
and government connectivity with a different coverage and service model;
Amazon's Kuiper programme is building a competing constellation; and several
regional operators serve specific markets.

It is not yet a drop-in replacement. Coverage, terminal availability, roaming
arrangements and regulatory approval vary by country. A site that needs a
second LEO path today may find that the second operator does not serve its
waters, its airspace or its country. The practical choice is often Starlink or
nothing.

## Where Starlink actually wins

| Requirement | Winner |
|---|---|
| Gigabits to a dense urban building | Fibre |
| Lowest cost per gigabyte in coverage | LTE/5G |
| Mature enterprise SLA and support | GEO VSAT |
| Low latency from a remote site | Starlink / LEO |
| Install in an afternoon with no technician | Starlink |
| Works after terrestrial infrastructure fails | Starlink / LEO |
| A second independent path | Anything that is not the same vendor |

Starlink is excellent at being the first path to a difficult site. It is a poor
choice for being the **only** path, because the terminal is closed, centrally
managed and replaceable only through the vendor's own process.

## The trade nobody prices

Every alternative above has a failure mode the customer can influence. Fibre
can be re-spliced. LTE can be re-aimed or moved to another network. GEO VSAT
has a service contract with response times. A Starlink terminal that will not
boot has one path: the vendor's support queue, then an RMA.

That is not a reason to avoid Starlink. It is a reason to price the second path
into the design and to keep the terminal's firmware and link state monitored.

**Next: Part 5 — inside the dish, where the firmware chain has no recovery port.**
