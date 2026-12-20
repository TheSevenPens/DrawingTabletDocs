# Power delivery

## Overview

In this doc, **power delivery** refers specifically to **upstream power delivery** (also called **reverse charging** or **power pass-through**): the ability of a drawing tablet to send power back to an attached computer, tablet, or phone.

*Note on terminology:* **USB Power Delivery (USB-PD)** is the broader USB-C standard for negotiating power in *either* direction. On a tablet spec sheet, seeing "supports PD" often just means the pen display can be powered *by* a USB-PD wall charger — **not** that it can charge your laptop. For powering the tablet itself, see [Powering a drawing tablet](powering-drawtabs.md).

## Pen displays

When a pen display gets power from its wall power adapter or a powered hub, it MIGHT be able to deliver power back to an attached computer over the same USB-C cable. This is still a **very rare** feature for pen displays.

When available, it is very convenient because it can simplify cabling — letting a single USB-C cable carry video, pen data, and charging power to a laptop.

### Explicit power delivery support

Some pen displays are explicitly designed to support upstream power delivery.

For example, the [Huion Kamvas Pro 19](../../catalog/drawtabs/huion/huion-gt1902-notes.md):

* It is designed to be used with its 65W power adapter.
* When connected to a laptop over USB-C, it can deliver up to 40W of power to the laptop.

### Unofficial low-wattage output

Some other pen displays, such as the [Wacom Cintiq 24 (2025)](../../catalog/drawtabs/wacom/wacom-cintiq/wacom-dth246-notes.md), are not explicitly marketed as supporting power delivery, but will still deliver a small amount of power to a connected device. Usually this is enough to slowly charge a phone or small accessory, but too low to meaningfully charge a laptop (many laptops ignore charging below ~15–20W or show a slow-charger warning).

## What is required for it to work

For a pen display to send power to your computer or phone:

* **A USB-C to USB-C connection:** Power delivery only works over USB-C (not HDMI + USB-A), and the cable must support both video/data and power delivery. See [Connecting a pen display with USB-C](../../guides/connecting/connecting-pen-display/connecting-pen-display-usbc.md).
* **External power to the display:** The pen display itself must be plugged into its wall power adapter (or a sufficiently powerful USB-PD charger/hub) so it has extra wattage to pass along.
* **Host port support:** The computer or phone's USB-C port must accept USB-C charging (most modern laptops and Android phones do; desktop PCs do not).

## Wattage expectations

Even when a pen display supports power delivery, check whether its output wattage matches your device:

* **Around 40W** (like the Kamvas Pro 19) is enough to keep a phone, tablet, or lightweight laptop (such as a MacBook Air or ultrabook) charged, and will slow battery drain on a heavier 65W–100W+ laptop — though it won't keep a power-hungry workstation or gaming laptop at 100% under heavy load.
* **Low-wattage output (under ~15W)** may trickle-charge a phone, but generally won't charge a laptop.

## Pen tablets

Pen tablets are not capable of power delivery to a computer.

