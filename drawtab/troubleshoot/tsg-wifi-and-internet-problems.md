# TSG: WiFi and Internet problems with drawing tablets

## Overview

Sometimes people report that plugging in their drawing tablet slows down, disconnects, or completely cuts off their WiFi connection or internet access.

It isn't a super-common problem, but it does happen across multiple tablet brands. Many of the reports below involve **pen displays**, though screenless tablets and USB hubs can occasionally trigger networking issues too.

This is one of the trickiest problems to troubleshoot because it falls into **two very different categories** that look the same on the surface:

* **WiFi problems:** The most common case in drawing-tablet reports (many people say "my internet died" when they mean their WiFi dropped). These are usually caused by local radio-frequency (RF) interference or physical proximity to a WiFi antenna.
* **Wired Ethernet / non-WiFi problems:** No WiFi is involved at all. These are usually caused by a USB hub or dock, USB port issues, power draw, or a new network interface taking over routing.

Because the fixes for these two categories are completely different, start by checking which one applies to you.

## First: are you on WiFi or wired Ethernet?

* **If your computer is connected by wired Ethernet (no WiFi):** Skip the WiFi sections below and jump straight to [If wired Ethernet is affected](#if-wired-ethernet-is-affected).
* **If your computer is connected by WiFi:** Continue below.

{% hint style="info" %}
**Quick fixes to try first (WiFi users):** Move and uncoil the tablet's cables away from your computer/antennas, try connecting to your **5 GHz** (or **6 GHz**) WiFi network if you see one, or test with an **Ethernet** cable. If one of those solves it, you can stop here.
{% endhint %}

## Check what actually stops working (WiFi)

Plug in your tablet. When the problem starts, check what is actually happening on your computer:

* **WiFi disappears from your settings (the adapter vanishes):** You are not just seeing *"Not connected"* or *"No internet"* - the **WiFi option itself disappears** from your menu/settings, or the WiFi toggle will not turn on at all.
  * **Windows:** Open **Settings > Network & internet** and check if **Wi-Fi** is still listed. To double-check the hardware, right-click the **Start** button, click **Device Manager**, expand **Network adapters**, and look for your WiFi adapter (usually has **"Wi-Fi"**, **"Wireless"**, or **"802.11"** in the name). If it disappears when you plug in the tablet - or shows a yellow warning icon - Windows has lost the adapter itself.
  * **macOS:** Open **System Settings > Network** (or click the Wi-Fi icon in the top-right menu bar) and check if Wi-Fi is missing or says **"Wi-Fi: No Hardware Installed."** To double-check the hardware, hold the **Option** key, click the **Apple menu ()** in the top-left, click **System Information...**, and check **Network > Wi-Fi** (or **Hardware > USB** if you use a USB WiFi dongle).
  * If the adapter itself is vanishing, this is usually a USB port/hub or hardware issue rather than radio interference. Try plugging a USB WiFi adapter directly into another port away from the tablet's hub, and test the original port with another USB device.
* **WiFi disconnects or gets very slow:** This usually points to local radio-frequency (RF) interference. Work through Step 1 and Step 2 below.
* **WiFi stays connected, but websites stop loading:** Check if another device (like a phone with cellular data turned off) on the **same WiFi network and band** still loads pages. On Windows, you can also [ping your WiFi default gateway](https://support.microsoft.com/en-us/windows/fix-wi-fi-connection-issues-in-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c) before and after plugging in the tablet - new packet loss or high latency points to the local WiFi link, while stable gateway replies point to DNS, a VPN, or your internet connection rather than the tablet's cables.

## Step 1: Narrow down what triggers it (WiFi)

Before buying new cables or changing lots of settings, run a few quick checks. Change only one thing at a time, and repeat a quick speed test twice (tablet unplugged vs. plugged in) to rule out coincidence:

* **Same-network phone check:** Put your phone right next to your computer on the **same WiFi network and band** (with cellular data turned off). If the phone works fine while only your computer slows down or drops, the issue is local to your computer and its cabling.
* **Wired / Ethernet check (rule out non-WiFi causes):** If you can, temporarily connect your computer with an Ethernet cable (plugged directly into the computer, not into the tablet's USB hub) and test again with the tablet plugged in. If wired internet *also* slows down or fails, skip Step 2 and jump to [If wired Ethernet is affected](#if-wired-ethernet-is-affected).
* **Video vs. USB test (for pen displays):**
  * **Split / 3-in-1 cables:** Keep external power connected, unplug only the HDMI/video cable (leave USB data plugged in), and check WiFi. Then plug video back in, unplug USB data, and confirm the screen still stays on (if the screen goes dark, the test changed two things). If WiFi only drops when the screen is actively displaying video, you are very likely dealing with interference from the display connection.
  * **Single USB-C cable:** Since you cannot unplug USB data separately, leave the cable plugged in and turn that display off in your computer's display settings (or switch to pen-tablet-only mode if your model supports it). If WiFi recovers when the video output turns off, the display signal is the likely trigger.
  * **Screenless pen tablets:** Skip the video steps. If you connect via **Bluetooth**, test wired over USB - Bluetooth shares the 2.4 GHz band with WiFi.
* **Resolution or refresh-rate test (for pen displays):** Temporarily switch the pen display to a different supported resolution or refresh rate. In some hardware setups, a specific video mode's clock frequency can land right on a WiFi channel. If WiFi recovers in another mode, the video signal is the likely cause.

### Built-in diagnostic tools (optional)

If you want harder evidence of what is happening the moment you plug the tablet in:

* **macOS (live signal and noise):** Hold **Option** and click the Wi-Fi icon in the menu bar to see **RSSI** (signal strength, in dBm) and **Noise** (interference floor, in dBm). Even if WiFi bars look full, a small gap between signal and noise (under ~15 dB) causes stalls and drops. From that same menu, open **Wireless Diagnostics** and choose **Window > Performance** to graph signal and noise live while you plug and unplug the tablet.
* **Windows (`netsh`):** Run `netsh wlan show interfaces` in Command Prompt before and after plugging in the tablet to compare band, channel, and signal. For disconnect history and reason codes, run `netsh wlan show wlanreport` in an Administrator Command Prompt and open `C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html`.
* **Live cable test:** Leave a continuous ping to your router's default gateway running (`ping -t <gateway>` on Windows, `ping <gateway>` on macOS) while you move or uncoil cables so you can see packet drops stop in real time.

## Step 2: Fixes for WiFi problems

These steps are specifically for **WiFi** issues, ordered from quickest and least invasive to more involved:

### 1. Create physical distance from your WiFi antenna

RF interference drops off quickly with distance - even a few inches can make a big difference, and this takes seconds to test:

* **Uncoil and reroute slack cables:** Do not leave extra HDMI or USB cable slack coiled up behind your laptop or desktop, and keep video cables from crossing directly between rear WiFi antennas. Simply uncoiling and draping the cable away from the computer has fixed WiFi drops for some people.
* **Desktop with PCIe or motherboard WiFi:** Reposition the rear antennas away from the GPU's HDMI/DisplayPort cables. If your antennas screw directly onto the back of the PC case, switching to a corded magnetic-base antenna placed up on your desk often helps a lot.
* **Desktop with a USB WiFi dongle:** Move the WiFi dongle to another USB port farther from the tablet's cables, or put the dongle on a compatible USB extension cable (note that a USB 2.0 extension can limit speed on a USB 3 WiFi adapter).
* **Laptop (including MacBooks):** Try plugging the tablet or USB-C adapter into the port farthest from the screen hinge, or on the opposite side of the laptop. Avoid setting the tablet or USB hub right behind the laptop hinge where internal WiFi antennas are commonly placed. If you use the laptop with the lid closed (clamshell mode), test with the **lid open** - closing the lid changes antenna orientation and can weaken reception.

### 2. Check power, USB ports, and Windows power management

* If your pen display supports external wall power from the manufacturer, use the **manufacturer-supported power adapter** rather than drawing power from your computer's USB port.
* If the problem starts as soon as you plug in the power brick, try a different wall outlet or power strip.
* Plug your drawing tablet directly into the computer rather than sharing a USB hub with a USB WiFi adapter.
* **Windows power settings (especially for USB WiFi adapters):** In **Control Panel > Power Options > Change plan settings > Change advanced power settings**, try setting **USB settings > USB selective suspend setting** to **Disabled** and **Wireless Adapter Settings > Power Saving Mode** to **Maximum Performance**. In **Device Manager > Network adapters**, open your WiFi adapter's **Properties > Power Management** tab and uncheck *"Allow the computer to turn off this device to save power."*

### 3. Try a different video path, cable, or adapter

* If your pen display and computer support it, try **DisplayPort** or a direct **USB-C (DisplayPort Alt Mode)** cable instead of HDMI (or vice versa). Neither path is guaranteed to be cleaner in every setup, so treat it as an alternative path to test.
* If you are using a USB-C-to-HDMI adapter or hub, try a different, better-shielded adapter - cheap dongles are a frequent source of RF leakage.
* If your tablet uses a standard detachable HDMI cable, try a shorter, better-shielded HDMI cable.
* **Snap-on ferrite chokes** near the cable connectors are a cheap experiment to try last, though results are mixed and I have not seen a confirmed drawing-tablet fix from them alone. (Avoid wrapping cables or connectors in kitchen aluminum foil - conductive foil can short exposed contacts.)

### 4. Switch WiFi bands (2.4 GHz vs. 5 GHz / 6 GHz)

Most home routers broadcast WiFi on two (or three) radio frequencies: **2.4 GHz** (reaches farther through walls) and **5 GHz** (faster, shorter range; newer routers also support **6 GHz**).

Switching from **2.4 GHz to 5 GHz** (or **6 GHz**) is one of the most effective fixes for USB 3.x, USB-C hub/dongle, and Bluetooth interference. Conversely, if you are already on **5 GHz** and WiFi drops when your pen display is connected, try **2.4 GHz** - a few people report the problem on 5 GHz instead.

**How to check which band you are on right now:**

* **Windows 10 / 11:** Open **Settings > Network & internet > Wi-Fi**, click your connected network's **Properties**, and scroll down to **Network band** (it will say `2.4 GHz`, `5 GHz`, or `6 GHz`).
* **macOS:** Hold the **Option** key and click the **Wi-Fi icon** in the top-right menu bar. Look at the **Channel** line - it shows the band in parentheses (for example, `Channel: 6 (2.4 GHz, ...)` or `Channel: 149 (5 GHz, ...)`).

**How to switch bands:**

* **Check your WiFi list first:** Some routers show two separate network names, like `HomeWiFi` and `HomeWiFi-5G`. If you see both, simply connect to the other one.
* **Windows (if your router only shows one network name):** Right-click the **Start** button, open **Device Manager**, expand **Network adapters**, double-click your WiFi adapter, go to the **Advanced** tab, look for **Preferred Band** (wording varies by card), select **Prefer 5GHz band** (or **Prefer 2.4GHz band**), and click **OK**.
* **macOS (if your router only shows one network name):** macOS does not have a built-in band preference setting, so you will need to log into your router's app or admin page and give the 2.4 GHz and 5 GHz networks separate names.
* **Optional - router channels:** If you are stuck on 2.4 GHz, try changing your router's channel between **1, 6, and 11** (or a non-DFS channel like 36 or 149 on 5 GHz). Keep in mind that changing channels helps less with USB 3.x noise, which spreads across the entire 2.4 GHz band.

### 5. Switch to wired Ethernet (if you are on WiFi)

If you are currently on WiFi and none of the steps above fixed the drops, connecting your computer with an **Ethernet cable** is the most reliable workaround because it bypasses WiFi radio interference altogether. Plug Ethernet directly into the computer if you can - not into the same USB hub as the tablet.

## If wired Ethernet is affected

If your computer is on **wired Ethernet** (no WiFi involved) - or if Step 1 showed that wired internet *also* fails when you plug in the tablet - radio interference is not the issue. You are dealing with a USB, hardware, power, or software networking problem instead:

* **Bypass USB hubs and docks:** Plug the drawing tablet directly into a USB port on your computer, and plug Ethernet directly into the computer rather than through the same USB hub or dock. High-draw or noisy devices on a shared hub can reset the hub or knock out other devices on it.
  * *Real-world example:* On a desktop connected only by wired Ethernet (no WiFi), plugging a SanDisk external USB SSD into a USB 3.0 hub caused the network connection - and sometimes even the mouse - to stop working. Moving the SSD off the hub and plugging it directly into a port on the computer fixed it immediately. The same class of USB hub issue can happen with drawing tablets.
* **Try a different USB port on the computer:** Move the tablet to another USB port (for example, from front-panel ports to rear motherboard ports). A faulty or miswired USB port/header can disrupt onboard network adapters.
* **Check if a new network interface took over:** Plugging in a standalone/Android tablet (with USB tethering enabled) or a dock with an unplugged Ethernet jack can register a new network adapter that hijacks your computer's default internet route. Check **Settings > Network & internet** (Windows) or **System Settings > Network** (macOS) to see if a new wired/USB network connection appeared when you plugged the device in.
* **Check drivers, VPNs, and DNS:** Update your motherboard chipset, USB controller, and network adapter drivers, and test with any VPN temporarily turned off.

## Why this happens

If you are curious *why* plugging in a drawing tablet (or another USB/HDMI device) can affect your networking, the causes fall into two distinct groups:

### Electromagnetic / radio interference (WiFi)

* **RF noise from video signals:** High-speed video interfaces (HDMI and DisplayPort) can radiate radio-frequency noise into WiFi bands - especially when cables or adapters are poorly shielded or coiled near the computer. A well-documented non-tablet proof of this mechanism is the Raspberry Pi 4 losing 2.4 GHz WiFi specifically at 2560x1440 over HDMI (see Technical references below).
* **RF noise from USB 3.x links, hubs, and cables:** Intel documented in 2012 that active USB 3.0 SuperSpeed links can raise the 2.4 GHz noise floor by nearly 20 dB near a wireless receiver. Note that USB-C is just a connector shape - its presence alone does not mean USB 3 SuperSpeed signaling is active, and a screenless pen tablet running at USB 2.0 speed does not generate USB 3 noise on its own.
* **2.4 GHz band sharing (Bluetooth):** Wireless drawing tablets using Bluetooth or 2.4 GHz dongles share the 2.4 GHz band with WiFi.
* **Antenna proximity:** RF noise falls off rapidly with distance, which is why your phone two feet away can stay online while the computer next to the leaky cable or adapter loses WiFi.

More on EMI in general: [Electromagnetic Interference](../guides/general/electromagnetic-interference.md)

### Hardware, USB, and software causes (non-radio)

These can affect **wired Ethernet or WiFi**, with no radio interference involved:

* **Shared USB hubs, docks, and faulty ports:** Plugging a tablet or high-draw USB device into a USB hub or dock (especially one that also provides Ethernet or a USB WiFi dongle) can trigger power drops, bandwidth contention, or bus resets that knock out networking and other peripherals. A faulty or miswired USB port on the computer itself can cause similar dropouts.
* **Aggressive USB or WiFi power management:** Power-saving features like Windows USB Selective Suspend or turning off a network adapter to save power can cause a USB network adapter to drop when another USB device is connected.
* **Network routing / virtual adapters:** A standalone/Android tablet with USB tethering enabled, or a dock with an empty Ethernet port, can create a new network interface that the operating system tries to route traffic through instead of your working connection.
* **Drivers and background software:** Outdated chipset, USB controller, or network adapter drivers - or VPN/security software reacting to a new device - can interrupt connectivity.

## Technical references

* [Intel - USB 3.0 Radio Frequency Interference Impact on 2.4 GHz Wireless Devices (PDF)](https://www.usb.org/sites/default/files/327216.pdf)
* [Apple Support - Resolve Wi-Fi and Bluetooth issues caused by wireless interference](https://support.apple.com/en-us/102319)
* [RTL-SDR - Investigating why WiFi on the Raspberry Pi 4 doesn't work when running HDMI at 1440p](https://www.rtl-sdr.com/using-a-hackrf-to-investigate-why-wifi-on-the-raspberry-pi-4-doesnt-work-when-running-hdmi-at-1440p/) and [Enrico Zini's reproduction](https://www.enricozini.org/blog/2019/himblick/raspberry-pi-4-loses-wifi-at-2560x1440-screen-resolution/)

## Discussion threads

### Drawing tablet reports

* [Linus Tech Tips - Connecting a pen tablet (XP-Pen Artist 12) kills my WiFi](https://linustechtips.com/topic/1435062-connecting-a-pen-tablet-xp-pen-artist-12-kills-my-wifi/) 2022 - no confirmed fix
* [**r/techsupport - Graphics tablet disrupts wifi connection**](https://www.reddit.com/r/techsupport/comments/1qm4kpb/graphics_tablet_disrupts_wifi_connection/) 2026-01-25 - Huion Kamvas 22 Plus; reported fix: Ethernet
* [**r/wacom - My tablet might be ruining my wifi**](https://www.reddit.com/r/wacom/comments/13h4fuj/my_tablet_might_be_ruining_my_wifi/) 2023-05-13
* [**r/huion - KAMVAS 13 - No wifi when it’s plugged into my computer?**](https://www.reddit.com/r/huion/comments/wtmulg/kamvas_13_no_wifi_when_its_plugged_into_my/) 2022-08-20 - no replies / no fix
* [**r/huion - Kamvas Pro 13 cutting off internet**](https://www.reddit.com/r/huion/comments/u5rg79/kamvas_pro_13_cutting_off_internet/) 2022-04-17 - no fix found
* [**r/XPpen - Internet connection slows down when connecting my Tablet**](https://www.reddit.com/r/XPpen/comments/u3wusj/internet_connection_slows_down_when_connecting_my/) 2022-04-15 - suggestions: separate USB WiFi adapter and tablet across ports/hubs, or use Ethernet
* [**r/techsupport - Graphics tablet causes wifi to drop out when using HDMI (Huion Pro 13)**](https://www.reddit.com/r/techsupport/comments/mn1khm/graphics_tablet_causes_wifi_to_drop_out_when/) 2021-04-08 - HDMI-only trigger; reported fixes in thread: repositioning antennas, switching 5 GHz to 2.4 GHz
* [**r/wacom - Wacom one killing wifi connection**](https://www.reddit.com/r/wacom/comments/l02xhj/wacom_one_killing_wifi_connection/) 2021-01-18 - HDMI-only trigger with USB WiFi adapter
* [**r/wacom - Wifi Interference Problems**](https://www.reddit.com/r/wacom/comments/jpusqc/wifi_interference_problems/) 2020-11-07 - Wacom One + MacBook Air; 5 GHz died while 2.4 GHz worked; reported fix: shielding the Mini DP-to-HDMI adapter
* [**r/wacom - Internet Speed Drops Dramatically When Wacom One Tablet Is Plugged In**](https://www.reddit.com/r/wacom/comments/in4uaf/internet_speed_drops_dramatically_when_wacom_one/) 2020-09-05 - Wacom One + MacBook Pro; reported fix: switching to 5 GHz
* [**r/huion - Kamvas Pro 12 Internet/wi-fi problems**](https://www.reddit.com/r/huion/comments/icegs1/kamvas_pro_12_internetwifi_problems/) 2020-08-18 - self-resolved after repeatedly replugging HDMI (no clear fix)
* [**r/huion - kamvas 16 pro + macbook pro 15 = no 2.4ghz wifi**](https://www.reddit.com/r/huion/comments/fm12b3/kamvas_16_pro_macbook_pro_15_no_24ghz_wifi/) 2020-03-20 - HDMI-to-USB-C dongle killing 2.4 GHz while 5 GHz worked
* [**r/wacom - Cintiq 22HDT interferes with WiFi when plugged in**](https://www.reddit.com/r/wacom/comments/8iny9u/cintiq_22hdt_interferes_with_wifi_when_plugged_in/) 2018-05-11
* [**r/wacom - Problem with Cintiq Pro 16 slowing down internet**](https://www.reddit.com/r/wacom/comments/7g6f6w/problem_with_cintiq_pro_16_slowing_down_internet/) 2017-11-28 - WiFi dropped from 35 Mbps to 0.5 Mbps (Ethernet unaffected); reported fix: swapping USB-C ports on the Cintiq (which capped resolution at 2K instead of 4K and restored WiFi)

### Related non-tablet reports (USB / HDMI / docks)

* [**r/sysadmin - I just solved the strangest tech problem I've ever come across.**](https://www.reddit.com/r/sysadmin/comments/1oc8b9p/i_just_solved_the_strangest_tech_problem_ive_ever/) 2025-10-21 - HDMI cable coiled behind laptop jammed WiFi; reported fix: uncoiling and routing the cable behind the desk
* [**r/archlinux - Internet Speed Drops to 1 Mbps on Wi-Fi For No Reason**](https://www.reddit.com/r/archlinux/comments/1mcgg0p/internet_speed_drops_to_1_mbps_on_wifi_for_no/) 2025-07-29 - commenter fixed a 500 Mbps to 35 Mbps drop by moving an HDMI cable crossing between desktop WiFi antennas
* [https://superuser.com/questions/820693/wi-fi-turns-off-when-usb-device-is-plugged-in](https://superuser.com/questions/820693/wi-fi-turns-off-when-usb-device-is-plugged-in) - WiFi adapter turning off when plugging into one specific USB port
