# Active Electrostatic AES pen tech

## Overview

Wacom introduced **Active Electrostatic (Active ES / AES)** pen technology in March 2014. Wacom positioned AES as a thinner, lower-cost alternative to EMR, aimed primarily at 2-in-1 laptops, tablets, and mobile devices.&#x20;

Wacom's dedicated creative drawing tablets continue to use EMR.

## Not compatible with EMR

AES works in a fundamentally different way from EMR. result:

* EMR tablets cannot use AES pens.
* EMR pens cannot be used with AES tablets.

## The basics

* **Power -** AES pens require a battery. May be replaceable or a rechargeable battery.
* **Sensor layer**&#x20;
  * EMR requires a dedicated electromagnetic digitier PCB the display.&#x20;
  * AES uses the capacitive touch sensor above the display
  * AES and processes both finger touch and pen input with a single controller IC, which allows thinner and less expensive screens.
* **How data is sent -**&#x20;
  * An AES pen emits an electrostatic signal from its tip that capacitively couples with the screen's row/column electrode grid.&#x20;
  * Position, hover, pressure, tilt (on AES 2.0 and newer), and barrel buttons are sent over this electrostatic link.
* **Bluetooth is optional -**&#x20;
  * Unlike the Apple Pencil, AES pens do not require Bluetooth pairing to write or draw.&#x20;
  * When an AES pen includes Bluetooth, it is typically only for extra features like top-button shortcuts, battery status, or firmware updates.
* **Multi-protocol pens -**&#x20;
  * Some  pens for Windows devices (such as the Wacom Bamboo Ink, Dell Active Pens, and Lenovo Precision/Yoga Pens) support multiple active capacitive protocols - combining AES with MPP, WGP, or USI.

## AES versions

* **AES 1.0 -** The original generation. Typically supports 2,048 or 4,096 levels of pressure sensitivity, without tilt detection.
* **AES 2.0 -** Adds tilt detection, higher polling/report rates, and improved accuracy on supported devices. AES 2.0-only pens are generally not backward-compatible with AES 1.0-only digitizers, though many multi-protocol pens support both.
* **AES 3.0 -** Began appearing in 2026 2-in-1 laptops (such as Lenovo's Yoga 9i 2-in-1 Aura Edition Gen 11 with the Yoga Pen Gen 2), advertising up to 8,192 pressure levels, improved tilt and hover, and lower latency. Like earlier AES versions, it is aimed at convertible laptops rather than dedicated drawing tablets.

## Related tech

* **Wacom WGP** (Wacom Generic Pen) is a related Wacom active capacitive protocol closely tied to AES 2.0 and used in some Windows and Android tablets.
* [Apple Pencil tech](apple-pencil-tech.md), [MPP](mpp.md), and [USI](usi.md) all use active electrostatic / capacitive sensing as well, though each uses its own incompatible protocol.

## Official Wacom resources

* Wacom: [Active ES (AES) technology page](https://www.wacom.com/en-us/for-business/technologies/aes)
* Wacom Support: [What are the advantages of Active ES (Electrostatic) pen technologies?](https://support.wacom.com/hc/en-us/articles/1500006269061-What-are-the-advantages-of-Active-ES-Electrostatic-pen-technologies) ([archive](https://archive.is/wip/MT5Hf))
* Wacom Press Release (2014-03-11): [Wacom's New Pen Solution Strategy and Features of the Active ES](https://www.wacom.com/en-nz/about-wacom/news-and-events/2014/ap%201056)
* Wacom: [Patents list](https://www.wacom.com/en-us/patents) (includes a dedicated AES / Active Electrostatic section)

## Key Wacom AES patents

* [US9778761B2 — Capacitive stylus pen](https://patents.google.com/patent/US9778761B2/en) — capacitive tip electrode, variable-capacitor pressure sensor, and contactless charging
* [US10209829B2 — Position indicator, position detecting device](https://patents.google.com/patent/US10209829/en) — self-capacitance X/Y electrode sensing with modulated pen ID and status blocks
* [US11132074B2 — Active stylus](https://patents.google.com/patent/US11132074B2/en) — bidirectional uplink/downlink signaling explicitly describing the Active ES (AES) method
* [US11132895B2 — Method carried out in system including active stylus and sensor controller](https://patents.google.com/patent/US11132895/en) — spread-spectrum uplink synchronization between touch controller and active stylus

## Other resources

* IEC: [IEC TR 62908-1-3:2026 — Touch and interactive displays: Generic information on pen touch technology](https://cdn.standards.iteh.ai/samples/iec/iec-tr-62908-1-3-2026/544618ed1a894f4a9a52bef2d6a7202a/iec-tr-62908-1-3-2026.pdf) (sample PDF covering pen tech classification and AES terminology)
* [r/stylus Wiki: A Guide to Pressure-Sensitive Pens](https://www.reddit.com/r/stylus/wiki/index/)
* [r/stylus - About MPP and AES](https://www.reddit.com/r/stylus/comments/wu0rt1/about_mpp_and_aes/) 2022-08-22
