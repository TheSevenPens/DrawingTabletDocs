# PWM flicker

## Overview

PWM flicker is a visual artifact in certain displays that some people can see.

* Not all displays exhibit PWM flicker.
* Not all people are equally sensitive to flicker.
* For a given display, one person may not detect the flicker, while others might see it clearly.
* Since not everyone can see it, we have to use equipment such as a smartphone camera to help detect whether a display has it.
* Some people cannot see it, but they are still affected by it.

## Naming and terminology

* PWM stands for **Pulse Width Modulation**.
* You may see this referred to as **"PWM dimming"**.
* Displays that avoid PWM dimming are often marketed as **"flicker-free"**.

## Background

Display panels use different techniques to regulate their brightness levels:

* **PWM** - Rapidly switching the light source on and off so the screen looks dimmer on average. Ideally, the frequency is so high that a viewer cannot see it.
* **DC dimming** - Instead of turning the light source off and on, less power (lower current/voltage) is sent to it continuously.
* **Hybrid dimming** - Some displays use DC dimming at higher brightness levels and switch to PWM only below a certain brightness threshold.

How this works depends on the panel type:

* On **LCD** pen displays (most pen displays), PWM and DC dimming control the **LED backlight** behind the LCD panel. Many modern LCD pen displays are DC-dimmed (flicker-free).
* On **OLED** displays (such as the Wacom Movink 13 or OLED iPads and Android tablets), there is no backlight — PWM dims the self-emissive pixels directly. OLED panels are much more likely to use PWM dimming, often at lower frequencies.

## What determines whether the flickering will be seen

* **PWM frequency:** The higher the frequency, the less likely someone is to notice flicker. Low frequencies (such as 200–500 Hz) bother far more people than high-frequency PWM (1,000 Hz or several kHz).
* **Brightness level (duty cycle):** With PWM, lower brightness means longer "off" intervals in each cycle. Flicker is usually most noticeable at low brightness and often decreases or disappears at or near 100% brightness.
* **Modulation depth (amplitude):** How deeply the brightness drops during each cycle. A full on/off drop is much more noticeable than a shallow dip (such as the brief refresh-rate dip seen on some OLED panels).
* **Individual sensitivity:** Differences in eyes and brains mean some people are simply much more sensitive to flicker than others.

## Eye strain and headaches

Besides being visible and irritating, PWM flicker can cause eye strain, discomfort, or headaches for some people. Some people say they cannot consciously see PWM flicker, yet still experience eye fatigue or headaches from using a flickering display.

## What you can do if PWM flicker bothers you

* **Raise the display's hardware brightness:** Because PWM flicker is worst at low brightness (and some displays only turn on PWM below a certain level), raising the display's built-in brightness often reduces or eliminates it.
* **Combine high hardware brightness with software dimming:** If 100% hardware brightness is too bright for your room, you can keep the display's brightness high and dim slightly in software (at the cost of slightly reduced contrast).
* **Look for flicker-free displays:** If you know you're sensitive to PWM, check for DC-dimmed / flicker-free specs before buying, and test a new display within your return window.

## Testing tablets for PWM flicker

How I measure it across the full brightness range (0% to 100%): [Measuring PWM Flicker](../process/measuring/measuring-pwm-flicker.md).

## Resources

* [RTINGS - Image Flicker (PWM)](https://www.rtings.com/monitor/tests/motion/image-flicker)

