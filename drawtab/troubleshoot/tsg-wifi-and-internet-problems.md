# TSG: WiFi and Internet problems with drawing tablets

## Overview

Sometimes people report that plugging in their drawing tablet slows down, disconnects, or completely kills their WiFi connection or internet access.

It isn't a super-common problem, but it does happen, and people report it across all tablet brands. Almost every report involves a **pen display** rather than a screenless pen tablet.

This is one of the trickiest drawing tablet problems to troubleshoot because there is not just one single cause - several different physical and electrical issues produce the exact same symptom ("I plugged in my tablet and my WiFi died"). That is why a fix that works immediately for one person can do nothing for someone else.

## Why this happens

* **RF / Electromagnetic Interference (EMI) from cables and adapters (most common):** Pen displays carry high-frequency video signals (HDMI, DisplayPort, or USB-C DisplayPort Alt Mode) and often use thin 3-in-1 cables or USB-C-to-HDMI dongles. Poorly shielded HDMI cables, USB-C hubs/adapters, and USB 3.0 connections can radiate radio-frequency noise right inside the **2.4 GHz** and/or **5 GHz** WiFi bands. More here: [Electromagnetic Interference](../guides/general/electromagnetic-interference.md)
* **Physical proximity to your WiFi antenna:** RF noise drops off quickly with distance. That is why your phone sitting two feet away can stay online while the computer connected to the tablet loses WiFi completely. On laptops (especially MacBooks), internal WiFi antennas often sit near the display hinge right next to the USB-C or HDMI ports. On desktops, motherboard/PCIe WiFi antennas and rear USB WiFi dongles sit inches away from the GPU's HDMI port.
* **Shared USB controller or USB power draw:** If you use a USB WiFi adapter plugged into the same USB controller or hub as your tablet, electrical noise or power draw on that port can cause the WiFi adapter to slow down or drop out.
* **Power brick noise or rare OS network quirks:** Occasionally, a noisy AC power adapter causes interference as soon as it is plugged in. Rarely, plugging in a standalone/Android tablet over USB can make Windows detect a virtual network adapter and disable WiFi if a "disable wireless when wired" setting is active.

## Step 1: Narrow down what triggers it

Before buying cables or changing lots of settings, run these quick tests to see what is actually causing the drop:

* **Test which cable triggers it (Video vs. USB vs. Power):**
  * Unplug only the HDMI/video cable (leave USB plugged in) and check WiFi.
  * Plug the video cable back in, unplug the USB data cable, and check WiFi.
  * If WiFi only drops when the tablet is actively outputting a video signal, you are almost certainly dealing with RF interference from the display cable or video adapter.
* **Test the other WiFi band (2.4 GHz vs. 5 GHz):**
  * Switch your computer to the **other** band (from 2.4 GHz to 5 GHz, *or* from 5 GHz to 2.4 GHz).
  * If switching bands immediately fixes it, that confirms RF interference on the original band.
* **Test with a strong nearby signal:**
  * Turn on a mobile hotspot on your phone and set the phone right next to your computer. If your computer stays connected to the hotspot right next to it while dropping your router across the room, local RF noise is drowning out the weaker router signal.

## Step 2: Things to try

Try these roughly in order from easiest to most involved:

### 1. Switch WiFi bands (try both 5 GHz and 2.4 GHz)

* Switching from **2.4 GHz to 5 GHz** is one of the most common fixes, especially for USB 3.0 and USB-C hub/dongle interference (which heavily affects the 2.4 GHz band).
* If you are already on **5 GHz** and WiFi drops when HDMI is plugged in, try **2.4 GHz** - HDMI clock harmonics can hit the 5 GHz band too.
* If your router combines 2.4 GHz and 5 GHz under one network name (SSID), you may need to split them in your router settings or set a preferred band in your computer's WiFi adapter properties.
* You can also try changing your router's WiFi channel (for example, channel 1 vs. 11 on 2.4 GHz, or a non-DFS channel like 36 or 149 on 5 GHz).

### 2. Move the tablet's cables and adapters away from your WiFi antenna

* **Desktop with PCIe or motherboard WiFi:** Reposition the rear antennas away from the GPU's HDMI port. If your antennas screw directly onto the back of the PC case, switching to a corded magnetic-base antenna that sits up on your desk often helps a lot.
* **Desktop with a USB WiFi dongle:** Move the WiFi dongle to a different USB controller (for example, a front-panel port instead of the rear panel next to the GPU) or put the dongle on a short USB 2.0 extension cable to get it away from the tablet's cables.
* **Laptop (including MacBooks):** Try plugging the tablet or USB-C adapter into the port farthest from the screen hinge, or on the opposite side of the laptop.

### 3. Change the video cable, adapter, or connection type

* If your pen display and computer support it, try **DisplayPort** or a direct **USB-C (DisplayPort Alt Mode)** cable instead of HDMI.
* If you are using a cheap USB-C-to-HDMI adapter or hub, try a different, better-shielded adapter - dongles are a very common source of RF leakage.
* If your tablet uses a standard detachable HDMI cable, try a shorter, better-shielded HDMI cable.
* **Snap-on ferrite chokes** placed near the cable connectors are inexpensive and worth a try, though results are mixed. (Some people have had luck wrapping a leaky HDMI connector in aluminum foil as a quick test, but ungrounded foil is an unreliable long-term shield.)

### 4. Check power and USB ports

* Power the pen display from its **wall power adapter** instead of drawing power from your computer's USB port.
* If the problem appears as soon as you plug in the power brick, try a different wall outlet or power strip.
* Make sure a USB WiFi adapter and your drawing tablet are not plugged into the same USB hub.

### 5. Use Ethernet (the guaranteed workaround)

If you have tried the steps above and WiFi still drops, connecting your computer with an **Ethernet cable** (directly or via a USB-to-Ethernet adapter) completely bypasses WiFi RF interference. For people with stubborn setups, Ethernet is often the one fix that solves the problem for good.

## Discussion threads

Here are real-world reports and threads where people have discussed and solved this issue:

* [https://superuser.com/questions/820693/wi-fi-turns-off-when-usb-device-is-plugged-in](https://superuser.com/questions/820693/wi-fi-turns-off-when-usb-device-is-plugged-in)
* [**r/techsupport - Graphics tablet disrupts wifi connection**](https://www.reddit.com/r/techsupport/comments/1qm4kpb/graphics_tablet_disrupts_wifi_connection/) 2026-01-25 - Huion Kamvas 22 Plus; solved with Ethernet
* [**r/wacom - My tablet might be ruining my wifi**](https://www.reddit.com/r/wacom/comments/13h4fuj/my_tablet_might_be_ruining_my_wifi/) 2023-05-13
* [**r/huion - KAMVAS 13 - No wifi when it’s plugged into my computer?**](https://www.reddit.com/r/huion/comments/wtmulg/kamvas_13_no_wifi_when_its_plugged_into_my/) 2022-08-20
* [**r/huion - Kamvas Pro 13 cutting off internet**](https://www.reddit.com/r/huion/comments/u5rg79/kamvas_pro_13_cutting_off_internet/) 2022-04-17
* [**r/XPpen - Internet connection slows down when connecting my Tablet**](https://www.reddit.com/r/XPpen/comments/u3wusj/internet_connection_slows_down_when_connecting_my/) 2022-04-15 - separating USB WiFi adapter and tablet across USB hubs / Ethernet
* [**r/techsupport - Graphics tablet causes wifi to drop out when using HDMI (Huion Pro 13)**](https://www.reddit.com/r/techsupport/comments/mn1khm/graphics_tablet_causes_wifi_to_drop_out_when/) 2021-04-08 - HDMI-only trigger; antenna repositioning, foil test, and switching 5 GHz to 2.4 GHz
* [**r/wacom - Wacom one killing wifi connection**](https://www.reddit.com/r/wacom/comments/l02xhj/wacom_one_killing_wifi_connection/) 2021-01-18 - HDMI-only trigger with USB WiFi adapter
* [**r/wacom - Wifi Interference Problems**](https://www.reddit.com/r/wacom/comments/jpusqc/wifi_interference_problems/) 2020-11-07
* [**r/wacom - Internet Speed Drops Dramatically When Wacom One Tablet Is Plugged In**](https://www.reddit.com/r/wacom/comments/in4uaf/internet_speed_drops_dramatically_when_wacom_one/) 2020-09-05 - Wacom One + MacBook Pro; solved by switching to 5 GHz
* [**r/huion - Kamvas Pro 12 Internet/wi-fi problems**](https://www.reddit.com/r/huion/comments/icegs1/kamvas_pro_12_internetwifi_problems/) 2020-08-18
* [**r/huion - kamvas 16 pro + macbook pro 15 = no 2.4ghz wifi**](https://www.reddit.com/r/huion/comments/fm12b3/kamvas_16_pro_macbook_pro_15_no_24ghz_wifi/) 2020-03-20 - HDMI-to-USB-C dongle killing 2.4 GHz while 5 GHz worked
* [**r/wacom - Cintiq 22HDT interferes with WiFi when plugged in**](https://www.reddit.com/r/wacom/comments/8iny9u/cintiq_22hdt_interferes_with_wifi_when_plugged_in/) 2018-05-11
* [**r/wacom - Problem with Cintiq Pro 16 slowing down internet**](https://www.reddit.com/r/wacom/comments/7g6f6w/problem_with_cintiq_pro_16_slowing_down_internet/) 2017-11-28
