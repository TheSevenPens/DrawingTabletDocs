# Power delivery

## Overview

Can a drawing tablet charge your laptop or phone?

In this doc, **power delivery** refers specifically to power flowing **from the drawing tablet to the attached computer or phone** (often called **reverse charging**, **power pass-through**, or **upstream power delivery**).

*Note on terminology:* **USB Power Delivery (USB-PD)** is the broader USB-C standard for negotiating power in *either* direction. On a tablet spec sheet, seeing "supports PD" often just means the pen display can be powered *by* a USB-PD wall charger - **not** that it can charge your laptop. Look for a wattage explicitly listed as **power output to the host**. For powering the tablet itself, see [Powering a drawing tablet](powering-drawtabs.md).

## Pen displays

When a pen display gets power from its wall power adapter or a powered hub, it MIGHT be able to deliver power back to an attached computer over the same USB-C cable. This is still a **very rare** feature for pen displays.

When available, it is very convenient because it can simplify cabling - letting a single USB-C cable carry video, pen data, and charging power to a laptop.

### Explicit power delivery support

Some pen displays are explicitly designed to support reverse charging / host power delivery.

For example, the [Huion Kamvas Pro 19](../../catalog/drawtabs/huion/huion-gt1902-notes.md):

* It is designed to be used with its 65W power adapter.
* When connected to a laptop over USB-C, Huion specifies up to 40W of reverse charging power to the host device.

### Low-wattage or unofficial output

Some other pen displays deliver only a small amount of power to a connected device. For example, in my own testing of the [Wacom Cintiq 24 touch (2025) (DTH-246)](../../catalog/drawtabs/wacom/wacom-cintiq/wacom-dth246-notes.md), Wacom does not advertise host power delivery, yet connected Samsung devices showed charging activity. Unofficial or low-wattage output like this is typically only useful for phones or small accessories, not laptops.

## What is required for a single-cable setup

Receiving power alone only requires a charging-capable USB-C cable, but getting **video, pen data, and charging over one USB-C cable** requires all of the following:

* **Full-featured USB-C cable:** Power delivery does not work over HDMI + USB-A, and a charge-only USB-C cable won't carry video. You need a full-featured USB-C cable rated for DisplayPort Alt Mode video, data, and the required wattage. See [Connecting a pen display with USB-C](../../guides/connecting/connecting-pen-display/connecting-pen-display-usbc.md).
* **External power to the display:** The pen display itself must be plugged into its wall power adapter (or a sufficiently powerful USB-PD charger/hub) so it has surplus wattage to pass along.
* **Host port support:** The computer or phone's USB-C port must both **output video** (DisplayPort Alt Mode) and **accept USB-C charging** (most modern laptops and many Android phones do; desktop PCs do not accept power over USB-C).

## Wattage expectations

Even when a pen display supports host power delivery, check whether its output wattage matches your device:

* **Around 40W** (like the Kamvas Pro 19) is enough to charge a phone, tablet, or lightweight laptop (such as a MacBook Air or ultrabook). On a heavier 65W - 100W+ laptop, the laptop may still lose battery under load if it draws more power than the display supplies, or some laptops may reject lower-wattage power profiles altogether.
* **Low-wattage output** may trickle-charge a phone, but some laptops will ignore it completely or display a slow-charger warning.

## Pen tablets

Known pen tablets do not deliver power to a computer.

