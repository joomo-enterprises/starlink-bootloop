---
title: "Inside the Dish: A Phased Array With No Recovery Port"
slug: starlink-part-05-inside-the-dish
topic: endpoints
part: 5
status: published
---

# Part 5 — Inside the Dish: A Phased Array With No Recovery Port

![Inside the dish](images/part5-internals.jpg)

*The Gen 3 terminal is a phased-array antenna, a GPS receiver, a satellite
modem and a firmware image in a sealed case. It boots from an internal slot,
updates over the air, and offers no console, no local image and no recovery
mode. That is the hardware fact behind the bootloop.*

## The radio

A conventional VSAT dish is a curved reflector with a feed horn on an arm. It
must be pointed mechanically, and it stays pointed at one satellite. A
phased-array terminal is flat. It contains many small antenna elements, each
driven with a controlled phase delay. By changing those delays, the terminal
forms and steers a beam electronically, without moving.

It finds the sky, determines its orientation and position with GPS and
inertial data, then scans for satellites. Once locked, it can switch between
satellites as they move overhead, which is essential in a
low-orbit constellation where a satellite is only in view for a few minutes.

The same array is used for receive and transmit. A solid-state amplifier chain
drives the transmit side, and the terminal manages its own thermal load: snow-melt
heating in cold weather, derating or shutdown when hot. Those are firmware
decisions, not hardware switches.

## The modem and the power path

The dish contains the modem that modulates and demodulates the radio signal and
presents an Ethernet-like interface upward. Power arrives
over the same cable that carries data, through a PoE injector. The indoor router
provides Wi-Fi and routing and is a separate device with its own firmware.

This split matters for triage. A "dish offline" report can be a dish, injector,
cable, router, account or coverage problem. It exposes enough status to tell some
apart, but only while running.

## The firmware chain

The terminal runs a layered software stack: a bootloader, a low-level platform
image, and the application that speaks to the constellation and serves the
management interface. Starlink ships updates over the satellite link. The
terminal downloads an image, validates it, writes it to flash and reboots into
it. If the new image does not reach a working state, the bootloader is supposed
to recover.

How that recovery is implemented is not public. The field behaviour is
consistent with an A/B partition scheme — two slots, one active and one
fallback — but the bootloop reports suggest the fallback does not always engage
or does not always contain a usable image. Four mechanisms are plausible, and
the source record lists all four without choosing between them:

- A/B fallback that retries the same failed slot instead of reverting.
- A corrupted write caused by power loss or thermal brownout during flashing.
- A bootloader/application version mismatch that the update did not carry.
- A hardware revision the new image does not initialise correctly.

These mechanisms cannot be confirmed from outside. There is no serial console, no
JTAG header on the consumer unit, no USB recovery mode and no published
reflash tool.

## What the terminal exposes

While it is healthy, the terminal serves a local management API. Through the
Starlink app or the local address, an operator can read:

- Hardware and software version.
- Uptime and boot count.
- Obstruction and signal statistics.
- Whether the terminal is stowed, searching, or connected.
- Basic router status.

That is observability, not control. There is no command to select a boot
slot, upload an image, reset credentials or enter a recovery shell.

## Why the design is rational

A sealed, remotely managed terminal is the only economic way to operate
millions of units. It removes field configuration errors, keeps the fleet on a
consistent build, and lets the operator fix security problems without truck
rolls. Every alternative — a console port, a user-flashable image, a local
recovery switch — is also an attack surface and a support burden.

The trade is exact: **the operator gets a fleet that is easy to manage and
impossible to recover locally.** When the update path works, that is a good
bargain. When the update path is the thing that failed, there is no second way
in.

**Next: Part 6 — the smaller failures that look like the big one.**
