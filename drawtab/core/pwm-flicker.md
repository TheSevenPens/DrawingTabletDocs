# PWM flicker

## Overview

PWM flicker is a rapid variation in a display's light output that some people can perceive visually.

* Not all displays exhibit PWM flicker.
* Not all people are equally sensitive to flicker.
* For a given display, one person may not detect any flicker, while others might see it clearly.
* Some people report eye strain or headaches from flickering displays even when they cannot consciously see the flicker.
* Since not everyone can see it, a smartphone camera can be used as a quick screening check (though proper lab measurement requires a fast light sensor / photodiode).

## Naming and terminology

* PWM stands for **Pulse Width Modulation**.
* You may see this referred to as **"PWM dimming"**.
* Displays that avoid PWM dimming are often marketed as **"flicker-free"**.

## Background

Display panels use different techniques to regulate their brightness levels:

* **PWM** - Rapidly switching the light source on and off so the screen looks dimmer on average. Ideally, the frequency is high enough that a viewer does not notice it.
* **DC dimming** - Instead of turning the light source off and on, less power (lower current/voltage) is sent to it continuously. Note that DC dimming alone doesn't guarantee completely flat light output - for example, many OLED panels still have a slight brightness dip synced to their refresh rate even without PWM dimming.
* **Hybrid dimming** - Some displays use DC dimming at higher brightness levels and switch to PWM only below a certain brightness threshold.

How this works depends on the panel type:

* On **LCD** pen displays (most pen displays), PWM and DC dimming control the **LED backlight** behind the LCD panel. Many modern LCD pen displays are DC-dimmed (flicker-free).
* On **OLED** displays (such as the Wacom Movink 13 or OLED iPads and Android tablets), there is no backlight - PWM dims the self-emissive pixels directly. Historically, OLED panels often used lower-frequency PWM (around 240 - 480 Hz), though many newer 2024 - 2026 OLED tablets use much higher frequencies (1.9 - 3.8 kHz or more) - check reviews for your specific model.

## What determines whether the flickering will be seen

* **PWM frequency:** Higher frequencies are less likely to be noticed. As a rough reference, the **IEEE 1789-2015** lighting/flicker guidance recommends above ~1.25 kHz for low risk at full modulation and above ~3 kHz for no observable effect (even around 1 kHz, fast eye movement can sometimes reveal a stepped "phantom array" trail).
* **Brightness level (duty cycle):** Duty cycle is the fraction of each cycle the light stays on. At a fixed frequency, lowering brightness shortens the "on" time (and lengthens the "off" gap), which typically makes flicker more noticeable at low brightness and less noticeable near 100% brightness (though some displays still modulate at 100%).
* **Modulation depth (amplitude):** How deeply the brightness drops during each cycle. A full on/off drop is much more noticeable than a shallow dip.
* **Individual sensitivity:** Differences in eyes and brains mean some people are simply much more sensitive to flicker than others.

## Eye strain and headaches

Besides being visible and irritating, some people report eye strain, discomfort, or headaches when using a flickering display - including people who say they cannot consciously see the flicker. (If you get frequent headaches while working on a screen, keep in mind that other factors like brightness, glare, posture, and vision correction can also contribute.)

## What you can do if PWM flicker bothers you

* **Try raising the display's hardware brightness:** Because PWM flicker is often worst at low brightness (and hybrid-dimmed displays only turn on PWM below a certain threshold), raising the display's built-in brightness is worth trying - though it isn't guaranteed to eliminate modulation on every panel.
* **Combine high hardware brightness with software dimming (with caveats):** If high hardware brightness is too bright for your room, you can dim slightly in software. Keep in mind this reduces contrast and available tonal steps - which can introduce visible **banding in smooth gradients** and affect color-critical artwork (always verify finished artwork in your normal calibrated mode).
* **Look for flicker-free displays:** If you know you're sensitive to PWM, check for DC-dimmed / flicker-free measurements before buying, and test a new display within your return window.

## Testing tablets for PWM flicker

How I do a quick screening check across the full brightness range (0% to 100%): [Measuring PWM Flicker](../process/measuring/measuring-pwm-flicker.md).

*Note:* A smartphone camera preview is only a quick screening check, not a definitive lab measurement. Exposure time can average out very high-frequency PWM (so a clean preview doesn't prove a screen is completely flicker-free), and a phone's rolling shutter can also show faint bands from normal display refresh scanning rather than PWM. Definitive frequency and modulation-depth measurements require a fast photodiode sensor.

## Resources

* [RTINGS - Image Flicker (PWM)](https://www.rtings.com/monitor/tests/motion/image-flicker)

