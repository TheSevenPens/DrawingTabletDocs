# TSG: WiFi and Internet problems with drawing tablets

## Overview

Sometimes people report that plugging in their drawing tablet slows down, disconnects, or completely kills their WiFi connection or internet access.

It isn't a super-common problem, but it does happen across multiple tablet brands. Many of the reports below involve **pen displays**, though screenless tablets and USB hubs can occasionally trigger WiFi issues too.

{% hint style="info" %}
**Quick fix to try first:** Switch your computer to **5 GHz** (or **6 GHz**) WiFi, or connect with **Ethernet**. If that solves it, you can stop here.
{% endhint %}

This is one of the trickiest drawing tablet problems to troubleshoot because several different physical, electrical, and software issues can produce the exact same symptom ("I plugged in my tablet and my WiFi died"). That is why a fix that works immediately for one person can do nothing for someone else.

## First: check what actually stops working

Plug in your tablet. When the problem starts, check what is actually happening on your computer:

* **WiFi disappears from your settings (the adapter vanishes):** Check Device Manager / Network settings to see if your WiFi adapter is still listed. If you use a USB WiFi adapter, plug it directly into another port away from the tablet's hub, and test the original port with another USB device.
* **WiFi disconnects or gets very slow:** This usually points to local radio-frequency (RF) interference. Move the tablet's cables and any USB hub away from your WiFi antenna, and try the other WiFi band (Step 2 below).
* **WiFi stays connected, but websites stop loading:** Check if another device (like a phone with cellular data turned off) on the **same WiFi network and band** still loads pages. On Windows, you can also [ping your WiFi default gateway](https://support.microsoft.com/en-us/windows/fix-wi-fi-connection-issues-in-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c) before and after plugging in the tablet - new packet loss or high latency points to the local connection, while stable gateway replies point to DNS, a VPN, or your internet connection rather than the tablet's cables.

## Step 1: Narrow down what triggers it

Before buying new cables or changing lots of settings, run a few quick checks. Change only one thing at a time, and repeat a quick speed test twice (tablet unplugged vs. plugged in) to rule out coincidence:

* **Same-network phone check:** Put your phone right next to your computer on the **same WiFi network and band** (with cellular data turned off). If the phone works fine while only your computer slows down or drops, the issue is local to your computer and its cabling.
* **Wired / Ethernet check (rule out non-WiFi causes):** Connect your computer with Ethernet (or USB tethering from a phone) and test again with the tablet plugged in. If wired internet *also* slows down or fails, it is not WiFi interference - look at USB hubs/docks (especially hubs with built-in Ethernet), drivers, background software, or whether a standalone/Android tablet created a virtual network adapter.
* **Video vs. USB test (for pen displays):**
  * **Split / 3-in-1 cables:** Keep external power connected, unplug only the HDMI/video cable (leave USB data plugged in), and check WiFi. Then plug video back in, unplug USB data, and confirm the screen still stays on (if the screen goes dark, the test changed two things). If WiFi only drops when the screen is actively displaying video, you are very likely dealing with interference from the display connection.
  * **Single USB-C cable:** Since you cannot unplug USB data separately, leave the cable plugged in and turn that display off in your computer's display settings (or switch to pen-tablet-only mode if your model supports it). If WiFi recovers when the video output turns off, the display signal is the likely trigger.
  * **Screenless pen tablets:** Skip the video steps. If you connect via **Bluetooth**, test wired over USB - Bluetooth shares the 2.4 GHz band with WiFi.
* **Resolution or refresh-rate test (for pen displays):** Temporarily switch the pen display to a different supported resolution or refresh rate. In some hardware setups, a specific video mode's clock frequency can land right on a WiFi channel. If WiFi recovers in another mode, the video signal is the likely cause.

## Step 2: Things to try

Try these roughly in order from easiest to most involved:

### 1. Switch WiFi bands (and try a different channel)

* Switching from **2.4 GHz to 5 GHz** (or **6 GHz**, if your router and computer support it) is one of the most common fixes - especially for USB 3.x, USB-C hub/dongle, and Bluetooth interference, which heavily affect the 2.4 GHz band.
* If you are already on **5 GHz** and WiFi drops when your pen display is connected, try **2.4 GHz** - a few people report the problem on 5 GHz instead, and switching bands resolved it for them.
* Check which band your computer is actually using first. If your router combines bands under one network name (SSID), you can set a preferred band in your WiFi adapter settings or split the bands in your router settings.
* If you are stuck on 2.4 GHz, try changing your router's channel between **1, 6, and 11** (or try a non-DFS channel like 36 or 149 on 5 GHz). Keep in mind that changing channels helps less with USB 3.x noise, which spreads across the entire 2.4 GHz band.

### 2. Create physical distance from your WiFi antenna

RF interference drops off quickly with distance - even a few inches can make a big difference:

* **Desktop with PCIe or motherboard WiFi:** Reposition the rear antennas away from the GPU's HDMI/DisplayPort cables. If your antennas screw directly onto the back of the PC case, switching to a corded magnetic-base antenna placed up on your desk often helps a lot.
* **Desktop with a USB WiFi dongle:** Move the WiFi dongle to another USB port farther from the tablet's cables, or put the dongle on a compatible USB extension cable (note that a USB 2.0 extension can limit speed on a USB 3 WiFi adapter).
* **Laptop (including MacBooks):** Try plugging the tablet or USB-C adapter into the port farthest from the screen hinge, or on the opposite side of the laptop. Avoid setting the tablet or USB hub right behind the laptop hinge where internal WiFi antennas are commonly placed.

### 3. Try a different video path, cable, or adapter

* If your pen display and computer support it, try **DisplayPort** or a direct **USB-C (DisplayPort Alt Mode)** cable instead of HDMI (or vice versa). Neither path is guaranteed to be cleaner in every setup, so treat it as an alternative path to test.
* If you are using a USB-C-to-HDMI adapter or hub, try a different, better-shielded adapter - cheap dongles are a frequent source of RF leakage.
* If your tablet uses a standard detachable HDMI cable, try a shorter, better-shielded HDMI cable.
* **Snap-on ferrite chokes** near the cable connectors are a cheap experiment to try last, though results are mixed and I have not seen a confirmed drawing-tablet fix from them alone. (Avoid wrapping cables or connectors in kitchen aluminum foil - conductive foil can short exposed contacts.)

### 4. Check power and USB ports

* If your pen display supports external wall power from the manufacturer, use the **manufacturer-supported power adapter** rather than drawing power from your computer's USB port.
* If the problem starts as soon as you plug in the power brick, try a different wall outlet or power strip.
* Avoid plugging a USB WiFi adapter and your drawing tablet into the same USB hub.

### 5. Try Ethernet (the most reliable workaround)

If WiFi still drops after trying the steps above, connecting your computer with an **Ethernet cable** bypasses WiFi RF interference altogether. Plug Ethernet directly into the computer if you can (not into the same USB hub as the tablet, which can still drop if the hub itself is unstable).

## Why this happens

If you are curious *why* plugging in a drawing tablet can affect WiFi at all, there are a few documented mechanisms:

* **RF noise from video signals:** High-speed video interfaces (HDMI and DisplayPort) can radiate radio-frequency noise into WiFi bands - especially when cables or adapters are poorly shielded. A well-documented non-tablet proof of this mechanism is the Raspberry Pi 4 losing 2.4 GHz WiFi specifically at 2560x1440 over HDMI (see Technical references below).
* **RF noise from USB 3.x links, hubs, and cables:** Intel documented in 2012 that active USB 3.0 SuperSpeed links can raise the 2.4 GHz noise floor by nearly 20 dB near a wireless receiver. Note that USB-C is just a connector shape - its presence alone does not mean USB 3 SuperSpeed signaling is active, and a screenless pen tablet running at USB 2.0 speed does not generate USB 3 noise on its own.
* **2.4 GHz sharing (Bluetooth):** Wireless drawing tablets using Bluetooth or 2.4 GHz dongles share the 2.4 GHz band with WiFi.
* **Non-radio causes:** Faulty USB ports or hubs, a dock with its own Ethernet port, background software, or an Android/standalone tablet enabling USB tethering can disrupt internet access even without RF interference.

More on EMI in general: [Electromagnetic Interference](../guides/general/electromagnetic-interference.md)

## Technical references

* [Intel - USB 3.0 Radio Frequency Interference Impact on 2.4 GHz Wireless Devices (PDF)](https://www.usb.org/sites/default/files/327216.pdf)
* [Apple Support - Resolve Wi-Fi and Bluetooth issues caused by wireless interference](https://support.apple.com/en-us/102319)
* [RTL-SDR - Investigating why WiFi on the Raspberry Pi 4 doesn't work when running HDMI at 1440p](https://www.rtl-sdr.com/using-a-hackrf-to-investigate-why-wifi-on-the-raspberry-pi-4-doesnt-work-when-running-hdmi-at-1440p/) and [Enrico Zini's reproduction](https://www.enricozini.org/blog/2019/himblick/raspberry-pi-4-loses-wifi-at-2560x1440-screen-resolution/)

## Discussion threads

Here are real-world reports where people have discussed this issue:

* [https://superuser.com/questions/820693/wi-fi-turns-off-when-usb-device-is-plugged-in](https://superuser.com/questions/820693/wi-fi-turns-off-when-usb-device-is-plugged-in) - WiFi adapter turning off on one USB port
* [Linus Tech Tips - Connecting a pen tablet (XP-Pen Artist 12) kills my WiFi](https://linustechtips.com/topic/1435062-connecting-a-pen-tablet-xp-pen-artist-12-kills-my-wifi/) 2022 - no confirmed fix
* [**r/techsupport - Graphics tablet disrupts wifi connection**](https://www.reddit.com/r/techsupport/comments/1qm4kpb/graphics_tablet_disrupts_wifi_connection/) 2026-01-25 - Huion Kamvas 22 Plus; reported fix: Ethernet
* [**r/wacom - My tablet might be ruining my wifi**](https://www.reddit.com/r/wacom/comments/13h4fuj/my_tablet_might_be_ruining_my_wifi/) 2023-05-13
* [**r/huion - KAMVAS 13 - No wifi when it’s plugged into my computer?**](https://www.reddit.com/r/huion/comments/wtmulg/kamvas_13_no_wifi_when_its_plugged_into_my/) 2022-08-20
* [**r/huion - Kamvas Pro 13 cutting off internet**](https://www.reddit.com/r/huion/comments/u5rg79/kamvas_pro_13_cutting_off_internet/) 2022-04-17
* [**r/XPpen - Internet connection slows down when connecting my Tablet**](https://www.reddit.com/r/XPpen/comments/u3wusj/internet_connection_slows_down_when_connecting_my/) 2022-04-15 - suggestions: separate USB WiFi adapter and tablet across ports/hubs, or use Ethernet
* [**r/techsupport - Graphics tablet causes wifi to drop out when using HDMI (Huion Pro 13)**](https://www.reddit.com/r/techsupport/comments/mn1khm/graphics_tablet_causes_wifi_to_drop_out_when/) 2021-04-08 - HDMI-only trigger; reported fixes in thread: repositioning antennas, switching 5 GHz to 2.4 GHz
* [**r/wacom - Wacom one killing wifi connection**](https://www.reddit.com/r/wacom/comments/l02xhj/wacom_one_killing_wifi_connection/) 2021-01-18 - HDMI-only trigger with USB WiFi adapter
* [**r/wacom - Wifi Interference Problems**](https://www.reddit.com/r/wacom/comments/jpusqc/wifi_interference_problems/) 2020-11-07
* [**r/wacom - Internet Speed Drops Dramatically When Wacom One Tablet Is Plugged In**](https://www.reddit.com/r/wacom/comments/in4uaf/internet_speed_drops_dramatically_when_wacom_one/) 2020-09-05 - Wacom One + MacBook Pro; reported fix: switching to 5 GHz
* [**r/huion - Kamvas Pro 12 Internet/wi-fi problems**](https://www.reddit.com/r/huion/comments/icegs1/kamvas_pro_12_internetwifi_problems/) 2020-08-18
* [**r/huion - kamvas 16 pro + macbook pro 15 = no 2.4ghz wifi**](https://www.reddit.com/r/huion/comments/fm12b3/kamvas_16_pro_macbook_pro_15_no_24ghz_wifi/) 2020-03-20 - HDMI-to-USB-C dongle killing 2.4 GHz while 5 GHz worked
* [**r/wacom - Cintiq 22HDT interferes with WiFi when plugged in**](https://www.reddit.com/r/wacom/comments/8iny9u/cintiq_22hdt_interferes_with_wifi_when_plugged_in/) 2018-05-11
* [**r/wacom - Problem with Cintiq Pro 16 slowing down internet**](https://www.reddit.com/r/wacom/comments/7g6f6w/problem_with_cintiq_pro_16_slowing_down_internet/) 2017-11-28
