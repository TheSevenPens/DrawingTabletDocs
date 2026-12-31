# XP-Pen Artist 16 3rd 2.5K (CD161QH) notes

## Overview

I like this tablet. It feels sturdy, the screen is sharp, and I have no complaints about how it draws. I'd rate it GOOD. The only thing holding it back from VERY GOOD is the pen it comes with, which is a good pen and not a very good pen.

**What I like**

* The build quality. This looks like a high quality device.
* The pixels are very sharp.
* It works with a single USB-C cable, and that cable is included.
* It works with the X3 Pro pen, which is a better pen than the X4 that comes with it. See [Other pens](#other-pens).

**What might bother you**

* It needed [calibration](#calibration), and the calibrate option is hard to find in the driver.
* The buttons are easy to press by accident with your arm.
* The [Huion Kamvas 16 Gen 3](../huion/huion-gs1563-notes.md) is a little cheaper and comes with a better pen. See [Comparisons and value](#comparisons-and-value).

**What I haven't tested yet**

* The included stand
* Hover, pen tilt in brushes, and PWM flicker
* Report rate. I tried a couple of websites that measure it, but I didn't trust the numbers.

## Video

{% embed url="https://www.youtube.com/watch?v=30kBHQ73kQA" %}

## Core links

* DrawTabData Explorer: [CD161QH specs](https://thesevenpens.github.io/DrawTabDataExplorer/entity/xppen.tablet.cd161qh)
* [Product page](https://www.xp-pen.com/product/artist-16-3rd-25k.html)
* [Product information](https://prtimes.jp/main/html/rd/p/000000050.000090174.html)

## Other links

The reviews in this table come from the [DrawTabData Explorer](https://thesevenpens.github.io/DrawTabDataExplorer/entity/xppen.tabletfamily.xppen_artistgen3). To add or fix a link, change it in DrawTabData.

| Source | Link | Date |
| --- | --- | --- |
| Seven Pens | [Tablets & Chill: XP-Pen Artist 16 3rd 2.5K, Chat, Q&A](https://www.youtube.com/watch?v=30kBHQ73kQA) | 2026-12-06 |

## Notes on specs

### 2.5K and FHD versions

* There are two versions of the Artist 16 3rd. This page is about the 2.5K one, which is 2560 x 1440. The other one is [FHD (CD161FH)](https://thesevenpens.github.io/DrawTabDataExplorer/entity/xppen.tablet.cd161fh).
* I got the 2.5K version because I've been ranting and raving about how much I love the Kamvas 16 Gen 3, and this is the equivalent from XP-Pen, with the same resolution.

### Size

* Normally I think 16 inches is too small for me, but I'm starting to like it a bit more because it's a convenient size. It's definitely an improvement over 12 or 13 inches.
* I do prefer a 16:10 aspect ratio to the 16:9 this tablet has. 16:10 makes it feel like a bigger tablet.

## Design

### Build quality

* It feels sturdy. It doesn't feel flimsy.
* It really looks like a bigger version of the [XP-Pen Artist 12 3rd](xppen-cd121fh-notes.md). I like the design, but I get that not everyone is going to like the industrial look on the left with the buttons.

### Bezels

* It feels bigger than I expected because the bezels are a little bit wider than I expected, especially on the left where the buttons are.

### Magnetic area for the pen

* There's a small, slightly shiny area on the tablet that is magnetic, and the pen sticks to it. It's not rock solid and the pen comes off easily. Probably not a super important feature, but it's there.

## Connections and power

### Ports

* Two USB-C ports on the right side. Both are recessed, and they aren't the same size.
* They are labeled: one is for the USB-C cable and the other is for the 3-in-1 cable.

### Included cables

* The two USB-C cables aren't labeled. The thicker, longer one with a little bit of green on it is the full-featured cable, so that's the one that carries video.
* It does come with a 3-in-1 cable. In my order from Amazon it was in a separate box, next to the tablet's own box. If you think yours is missing, check the rest of the package.

### Power

* It works with the single USB-C cable, connected to a dock. I didn't need the power adapter.
* You have to press the power button before the screen comes on.

## Setup and software

### Test setup

* Windows and Krita, with the bundled X4 pen, at the native 2560 x 1440 resolution. I used the latest XP-Pen driver for Windows, which was released on October 29.

### Scaling

* I had a tough time reading text at the default scaling, so I set Windows to 175% and later 150%.

### Calibration

* I would definitely recommend that you calibrate this one. The pointer was a bit off before I did, and it's in the right place now.
* When you calibrate, hold the pen the way you normally draw and keep your head where it would normally be. You're trying to put the pen on the red cross, not the mouse pointer.

### Finding the calibrate option in the driver

* I could not find the calibrate option, and I've seen many people who can't find it. It's a small crosshair icon on the same screen where the driver shows the tablet's buttons. If you hover over it, it says "calibrate".
* This is bad UI. XP-Pen should put some text on it, and also put it in the work area settings, which is where you'd expect it to be.

## Display experience

### Sharpness

* The pixels are very sharp. I looked at them up close with my [sharpness tester](../../../process/measuring/measuring-display-sharpness.md). The Huion Kamvas Pro 19 has a little bit of softness to the screen, and this doesn't have that.

### Anti-glare treatment

* Looks good. Pretty standard.

### Anti-glare sparkle

* There's a bit of sparkle, about the same as the new iPad mini with nano-texture glass. It's not very rainbowy. It just looks like there's a slight texture to the screen.
* It's not distracting. You have to put your eyes very close to the screen to see it.

### Brightness

* It's not super bright. You'd never look at this display and say "oh, this is bright". To be fair, I had two big lights shining down on it.

### Viewing angles

* No color shift, and a slight loss of contrast at severe angles. That's normal.

## Drawing experience

### Surface texture

* Good, and pretty standard. The pen feels nice on it. All pen displays feel pretty similar these days.

### Static tracking accuracy

* Good after [calibration](#calibration).

### Tilt compensation

* Good. There's a little bit of drift in some places, but I don't think you'll notice it. Wacom is probably better.

### Diagonal wobble

* GOOD, but I want to redo this test. Krita's smoothing may still have been on, and smoothing hides wobble.
* What I saw was very low wobble at slow, medium, and fast speeds. It's probably just very slightly more than I'm used to with Wacom.

### Pressure

* Pressure is well controlled. I can hold a thin stroke and go from thin to thick with no problems.
* I drew a lot of fast lines and dots, and it didn't miss any.

### X4 pen

* A good pen. It's about as good as the X3 Elite. No better, no worse.
* The [initial activation force](../../../core/pressure/iaf.md) is a bit higher than I'd like. I can feel the pen touching the surface before it starts to draw. You may notice this if you're used to a Wacom Pro Pen, but I think a normal user won't.
* The [maximum pressure](../../../core/pressure/maximum-physical-pressure.md) is decent.
* My measurements are here: [XP-Pen X4 pen notes](../../pens/xppen-pens/xppen-x4pen-notes.md)

### Low-pressure artifacts

* With a very large brush (about 450 to 500 px) and super light strokes, I see a little bit of bumpiness. That's normal, and some of it is my hand. Pressure smoothing makes it look better.

### Parallax

* Good. An iPad would be better, but for a pen display this is good.

### Pointer lag

* Normal. I do think XP-Pen has just a little bit more lag than Wacom and Huion, but I don't think most people would notice.

### Other pens

* The [X3 Pro](../../pens/xppen-pens/xppen-x3propen-notes.md) works. The buttons and the eraser work too, and the driver knows which pen is being used.
* You can definitely tell the X3 Pro is better. The initial activation force is lower, and it's very obvious. If you want to improve this tablet, get that pen.
* XP-Pen only lists the X4 for this tablet, so the X3 Pro may not be officially supported.

## Other inputs and controls

### Buttons and rollers

* Eight buttons and two rollers, all on the left side. They feel nice, and they are already mapped to something when you connect the tablet.
* One of the buttons changes what a roller does, which is interesting. I set one roller to zoom and the other to brush size.
* If your arm moves over them, you will probably press the buttons by accident. It happened to me while I was testing, so I disabled them.

### Brightness and power

* There are buttons for brightness and power near the ports.

## Ergonomics

### Desk stability

* There are rubber feet in the corners and more in the middle, which help keep the tablet from sagging. It doesn't slide around easily.

### Heat

* After about an hour at 100% brightness, it's slightly warm. You can feel a little more warmth toward the bottom and near the USB ports, and the left side is cooler. Nothing unusual, and no hot spots.

## Comparisons and value

Prices are what I saw in the US when I did the stream (2026-12-06).

| Tablet                                                                         | Price                    |
| ------------------------------------------------------------------------------ | ------------------------ |
| XP-Pen Artist 16 3rd 2.5K                                                      | $450                     |
| [Huion Kamvas 16 Gen 3](../huion/huion-gs1563-notes.md)                        | $425 (normally $500)     |
| [Wacom Cintiq 16 2025](../wacom/wacom-cintiq/wacom-dtk168-notes.md)            | $650 (normally $700)     |

* **Versus the Kamvas 16 Gen 3** - very comparable, and I think a person would be happy with either one. The Kamvas is probably slightly better: it has a better pen and it's a better deal. On the other hand, some people have problems with the [dials on the Kamvas](../huion/dial-problems-gs1333-gs1563.md). I haven't seen that with this tablet, but then again, it's a new tablet.
* **Versus the Cintiq 16 2025** - there's no doubt the Cintiq is a better tablet, but it's about $200 more. It also has a better pen, but I don't know if a normal person would notice. A replacement pen is about $100 to $130 for the Cintiq and about $50 for this one.
* **If you already have a brand you like** - if you're used to XP-Pen, go with XP-Pen. If you're used to Huion, go with Huion. I wouldn't switch brands unless you're really unhappy with yours.
