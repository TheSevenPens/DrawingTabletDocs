# Using a pen display as a monitor

## Overview

You can use a pen display like a regular monitor. However, there are a few things you should be aware of.

## Safety

**It's completely safe. It's safe for your pen display, your computer, and the cables connecting them.**

## Display panel technology

Monitors and pen displays do use some of the same panel technologies, but you'll see a much greater variation in monitors.

Monitors:

* IPS
* TN
* VA
* OLED

Pen displays:

* IPS (the vast majority)
* OLED (a handful of newer pen displays)

## OLED

OLED is a recent addition to pen displays. Starting in 2024, we've seen a small number of OLED pen displays arrive. This includes:

* Wacom Movink 13 (DTH-135)
* Xencelabs Pen Display 16 and 16 Lite
* XP-Pen Artist Ultra 16
* XP-Pen Artist Ultra 14.

More here: [OLED](../../tech/oled.md)

## Leaving them on continuously

### Pen displays that use LCD display panels

The VAST majority of pen displays use LCD display panels. Just like any monitor or TV that uses LCD panels you can just keep them on all the time.

I've used multiple pen displays as a second display and left them on 24/7. My computers are set to never sleep, so they are always showing something.

With some LCD panels, if they show the same thing on the screen, you may encounter a phenomenon called [**Image Persistence**](https://en.wikipedia.org/wiki/Image_persistence). This is normal. It is not a permanent change and is not screen burn-in ([https://en.wikipedia.org/wiki/Screen\_burn-in](https://en.wikipedia.org/wiki/Screen_burn-in)).

Specific pen displays I have used this way (each has been continuously turned on and showing something for several months at least):

* Wacom Cintiq Pro 16 DTH-167
* Wacom Cintiq Pro 27 DTH-271
* XP-Pen Artist Pro 16 GEN2 MD160QH
* Wacom One GEN1 (DTC-133)
* Wacom One 13 GEN2 (DTH-134)
* Wacom One 12 GEN2 (DTC-121)
* Huion Kamvas 22 Plus (GS2202)
* Huion Kamvas 13 (GS1331)
* Huion Kamvas Pro 16 Plus 4K (GT1562)
* Huion Kamvas Pro 24 4K (GT2401)
* Xencelabs Pen Display 24 (LPH2412U-A)

### Pen displays that use OLED display panels

How long OLED panels can last without issues like burn-in is unknown, but it is widely thought that their lifetime is less than that of an IPS panel. When using an OLED pen display as a regular monitor, the main concern is burn-in (permanent uneven wear) from static desktop UI elements like taskbars, menu bars, window borders, and browser tabs sitting in the same spot for hours. If you're an artist and you're using apps like Krita and Clip Studio Paint, this is of particular concern because we tend to leave these apps up all the time with their UI elements in the same place.&#x20;

Here's how I treat my OLED pen displays: I leave them on when I'm using them or for maybe a short period after, but I almost always turn them off or disconnect them when I am not using them.

In the time I have used pen displays with OLED panels, I haven't noticed any image degradation, but I'm not a heavy user of these panels. And as you can see, I don't leave them on 24/7.

For now, my recommendation is to turn off OLED pen displays if you are not actively using them, or let your computer put the display to sleep when idle.

More here: [OLED](../../tech/oled.md)

## Refresh rate

**60Hz is the norm** - Pen displays typically only go up to 60Hz. Higher refresh rates are uncommon - about 10 support refresh rates greater than 60Hz at the end of 2026. Expect this number to grow over time.

**Variable Refresh Rates (VRR)** - As far as I am aware, no pen displays as of 2026 support VRR technologies such as G-Sync or FreeSync.

More here: [Pen display refresh rate](../pen-displays/refresh-rate.md)

## Display response time&#x20;

* Most LCD pen displays have slower pixel response times (often 10 ms to 25 ms) than typical desktop or gaming monitors.&#x20;
* For general productivity, watching videos, or casual gaming, this is usually fine, though fast motion can show more ghosting than a gaming monitor. If low response time matters to you, OLED pen displays are much faster.&#x20;
* More here: [Display response time](../pen-displays/display-response-time.md)

## **HDR**

* Regular monitors increasingly offer HDR support. Can range from from basic HDR400 up to true local-dimming or OLED HDR.&#x20;
* Pen displays generally do not support true HDR.
* Pen displays say they offer an HDR-like experience, but I don't know how accurate those claims are.

## Display inputs and cabling

A monitor often has a variety of inputs. For example, most of the monitors I have support display inputs such as HDMI, DisplayPort, and USB-C.

Some pen displays have a variety of inputs. The Wacom Cintiq Pro 27 DTH-271 is a great example. It supports all of the inputs mentioned above.

But most modern pen displays now have only USB-C ports - usually two. One for a display signal & data and one for additional power if needed.

See: [Connecting a pen display](../connecting/connecting-pen-display/)

## Power cabling

Monitors tend to have the normal power cables and adapters.

Modern pen displays may also use normal power adapters. But some support getting power via their USB-C ports.

### <mark style="color:orange;">USB-C power delivery (from the display to your computer)</mark>

Terminology clarification <mark style="color:orange;">-</mark> formally <mark style="color:orange;">USB-C power delivery can go in either direction.</mark> But as I describe the topic in this document, I'm only talking about power delivery from the display to your computer.

USB-C monitor support for power delivery - Some USB-C monitors can deliver power out to charge a connected laptop over the same cable. However, this is certainly not universal among USB-C monitors.&#x20;

Display support for power delivery - Only a small number of pen displays are known to support power delivery. And of that small list, I only know of one model which supplies a significant amount of power&#x20;

* **Huion Kamvas Pro 19 (GT1902)**, which supports up to 40W of reverse charging to a connected laptop, phone, or tablet when powered by its included 65W PD adapter.&#x20;
* **ASUS ProArt pen display** supports up to 15W out
* **Wacom Cintiq 24 touch (2025)** outputs a very small, unadvertised amount of power that can slowly charge a phone - but neither is enough to charge a laptop.

### Built-in USB hubs

Many regular monitors include a built-in USB hub (multiple USB-A or USB-C ports, and sometimes Ethernet) so you can plug peripherals into the monitor.&#x20;

The vast majority of pen displays simply do not offer this feature. There are a few exceptions, but these tend to be larger professional pen displays.

* older **Wacom Cintiq Pro 24 / 32** models
* **Huion Kamvas Pro 24 (4K)**&#x20;
* Huion **Kamvas Pro 27**

## Aspect ratio

Typically, monitors have two common aspect ratios: 16:9 and 16:10. There are also a variety of widescreen and ultra-widescreen monitors that support many other aspect ratios.

Pen displays have much less diversity of aspect ratios. The vast majority of modern pen displays are exactly 16:9. A very small number are 16:10.

Learn more: [Active area aspect ratio](../../core/active-area/active-area-aspect-ratio.md)

## Display panel brightness

Pen displays aren't especially bright. Most are around 250 nits. Only a few are >= 300 nits.

More here: [Brightness](../pen-displays/brightness.md)

## Wide color gamut and sRGB clamping

Many modern pen displays cover wide color gamuts such as DCI-P3 or Adobe RGB.&#x20;

That is great for color-managed art apps, but when you use the pen display as a regular monitor in non-color-managed apps (such as the Windows desktop UI, some browsers, or games), colors can look overly saturated unless you clamp the display to sRGB.

More here: [Clamping wide-gamut displays to sRGB](clamping-to-srgb.md)

## VESA-mounting

Most often monitors support VESA mounting so you can attach them to a stand or an arm.

Many pen displays support VESA mounting as well. However, pen displays that are 16" or smaller often do not support VESA mounting. Likely, these sizes of pen displays are too thin to do so.

More here:

* [Monitor arms](../../catalog/accessories/arms/)
* [VESA](../../tech/vesa.md)

## Stands and ergonomics

Regular monitors almost always come with a stand that puts the screen near eye level.&#x20;

The story with pen displays is quite different, and there's a lot of variety. Depending on the specific model you get, it may come with

* no stand at all
* small flip-out legs
* a low slanted stand meant for drawing - and may not secure itself to the tablet, but simply rely on the tablet resting on top of it.
* An adjustable stand where the tablet is secured to the stand via VESA mounting.

If you use a pen display at that low desk-level angle as a regular monitor for hours, it can cause neck strain unless you raise it with a taller stand or a monitor arm (if the tablet supports VESA).

Using a monitor arm A pen display. is something you have to think about carefully, because not only is it a significant additional cost, but a monitor arm will also never keep the pen display completely stable. There'll always be a little bit of wobble when You press down to draw.

## Surface construction, glossy vs. matte, and text clarity

Virtually all modern pen displays have a protective glass layer above the display panel so the surface can handle repeated pen pressure. That glass is either etched glass or smooth glass with a matte anti-glare film on top. This means that all modern pen displays have anti-glare treatment (for both glare reduction and pen feel).

Regular monitors are constructed differently. Most desktop monitors do not have a protective glass layer over the panel; instead, the anti-glare layer is typically part of or laminated onto the front polarizer film. Also, unlike pen displays, some monitors are deliberately designed to be glossy (with no matte anti-glare treatment) because skipping the matte diffusion layer preserves deeper blacks and more vibrant perceived colors, at the cost of reflections.

One tradeoff of heavier etched glass or matte film on pen displays is that it can slightly soften fine text compared to a glossy or light-matte office monitor - something you may notice more when reading documents or browsing the web than when drawing.

## Anti-glare sparkle

It varies quite a bit among pen displays, but often they exhibit more Anti-Glare sparkle than monitors. Sometimes it is quite noticeable. Some people are very irritated by the visual effect of this anti-glare sparkle. More here: [Anti-glare sparkle](../pen-displays/ag-sparkle.md)

## Speakers

Many monitors come with built-in speakers. They usually sound terrible, but they can be useful. Almost no pen displays have built-in speakers. Only one I'm aware of in 2026 is the ASUS ProArt pen display.

A small number of pen displays do include a 3.5mm headphone jack:

* Huion Kamvas Pro 19
* Kamvas Pro 24 4K
* Kamvas Pro 24 GEN3
* Wacom Cintiq Pro 16 (2016)
* Cintiq Pro 24
* XP-Pen Artist 22 Plus
* Artist Pro 22 GEN2
* Artist Pro 27 (Gen 2)

**Be aware fo audio routing changes when you plug in a pen display with audio support** -  One thing to watch out for: when you connect a pen display that exposes an audio device (via its headphone jack or HDMI/DisplayPort audio), Windows or macOS may automatically switch your default audio output to the tablet. Because the tablet has no speakers, it can look like your computer lost sound until you switch your audio output back.

## Display settings (OSD, DDC/CI, and input switching)

* **OSD controls:** Regular monitors have physical buttons or a little "joystick" button for adjusting brightness, contrast, and color modes. Many pen displays have minimal or clunky physical OSD controls - or none at all, relying on the tablet driver software instead.
* **Software brightness control (DDC/CI):** Regular monitors commonly support DDC/CI, which lets desktop utilities (like Monitorian, Twinkle Tray, or BetterDisplay on macOS) adjust brightness from software. Pen displays rarely support DDC/CI reliably.
* **Input switching:** Monitors with multiple video ports let you connect more than one computer and switch inputs easily. Most pen displays only have a single active video input, and even multi-port models are usually less convenient to switch between computers.

## Picture-by-picture & Picture-in-picture

One of the benefits of supporting multiple display input ports is that it makes it possible to display two or more inputs simultaneously. Many monitors allow this now and it is very useful for very wide monitors. Pen displays do not support this feature.

## Heat

It's a common question whether pen displays would get too hot if they are used continuously. In my experience, pen displays don't get any hotter than a normal monitor. But on the other hand, your hands are not touching a monitor, whereas they will be touching your pen display. So it is likely that you're going to notice the heat more with the pen display. What you'll often find with a pen display is that the heat is a bit localized near the ports.

More here: [Heat](../ergonomics/heat.md)

## Noise

Monitors are almost always completely silent and don't even have fans. However, some pen displays, notably some Wacom Cintiq Pro models, have fans and are known for fan noise. If you are sensitive to noise, research this first.

## Mirroring vs. extending and display scaling

When you use a pen display as a second monitor alongside your main display, you will need to choose between mirroring and extending your desktop. My recommendation is that you should always use **extended** mode.

Keep in mind that your pen display and main monitor will often have different screen sizes and resolutions (for example, a 13" 1080p or 16" 4K pen display next to a 27" 1440p monitor), so you will likely need to configure per-display scaling in your operating system.

More here:

* [Mirroring or extending a display](mirroring-or-extending.md)
* [Fuzzy text on displays with macOS](../platforms/macos/display-resolution.md)

## Using the pen display with a laptop

A pen display can certainly be used as a secondary display for your laptop.

But make sure you are clear on:

* How it will connect
* That the display inside the tablet will need power. Your laptop may not be enough. You may need to use a power adapter. Even if your laptop is capable of supplying power, it may drain your battery faster than you expect.

## Drivers

If you are just planning on using the pen display as a monitor, the computer you connect it to does not need any tablet driver installed.

But you will need to install the drawing tablet driver in these cases:

* You intend to draw on the pen display.
* Some pen displays rely on the tablet driver to communicate with the pen display to adjust the brightness, color space, or contrast.
* To use auxiliary inputs such as buttons, dials, etc. on a pen display.
* To use touchscreens on pen displays, you may need to install the driver.

But if you're just looking to view a video signal on the pen display, you don't need to install drivers.
