# Pointer lag

## Overview

**Pointer lag** is the delay between the physical position of the pen and the position reported by the operating system. In other words, the computer thinks the pen is a little bit behind where it actually physically is.

All drawing tablets exhibit pointer lag to some degree. And despite any claims that you might see from drawing tablet manufacturers, there are no drawing tablets that have 0 pointer lag.&#x20;

Pointer lag is most noticeable when you have a drawing tablet with a screen - because your eyes let you easily compare where the physical tip of the pen is with where the computer thinks the pen is, which is represented by the position of the operating system pointer.

Pointer lag exists with pen tablets (screenless tablets) too, but usually the lag isn't as much, and it's much harder to notice because your eyes have nothing to compare the tip of the pen to, since you don't see the pointer on a screenless tablet.

Pointer lag is a dynamic behavior, so you don't see it if the pen isn't moving. You will notice it if the pen is in motion, and the faster the pen moves, the more lag You can notice.

{% hint style="info" %}
Pointer lag is about the computer's delay in understanding the pen's actual position. There's another kind of lag, which is brush lag, which is due to the delay in drawing a stroke after the computer has determined the pen's position. For lag specifically related to stroke rendering, see [Brush lag](lag.md).
{% endhint %}

<figure><img src="../.gitbook/assets/image (33).png" alt=""><figcaption></figcaption></figure>

## "Zero lag" does not exist

Claims of "zero lag" are incorrect.

* **"Zero lag" is impossible.**
* **All tablets have pointer lag.**
* **All pen displays show visible lag during fast movement.**

Review videos claiming "no lag" often demonstrate slow movements where lag is hard to see. During faster strokes, the gap between the pen and cursor is visible.

## Lag comparison

This video from Microsoft Research demonstrates how different amounts of lag looks like on a interactive touchscreen device: 100ms, 10ms, 1ms. And although it is a video about touch, it is instructive to frame our expectations about lag in pen displays.

{% embed url="https://www.youtube.com/watch?v=vOvQCPLkPt4" %}

What we observe in the video:

* 100ms of lag is not useable
* 10ms of lag is visible and irritating
* 1ms of lag is ideal

What this means for pen displays

* 1ms would be IDEAL for a pen displays.
* I don't know of any pen displays that get close to 1ms of lag
* Based on the video, I think pen displays have less than 10ms of lag - I would put it at maybe 5ms of lag based on what my eyes see.

## OS vs. Application lag

Applications receive pen data from the operating system. So an application cannot sense the pen position faster than the OS itself. If lag is visible on the desktop, it will persist in every application, though some apps use techniques such as position prediction to mask it.

## Variance between models

* **Pen tablets (screenless):** In my experience, there is a little bit of variance across different models of pen tablets. For example, most people would say that a Wacom Intuos Pro tablet has very little pointer lag. And they might notice that if they use non-Wacom brands, they exhibit enough lag that some people, especially people who have a lot of experience using pen tablets, would describe the feeling as the pointer being slightly floaty when following the pen. It's subtle, and many people would not notice the pointer lag in a pen tablet, or be able to compare the pointer lag across pen tablets. But if you're someone who, for example, plays the rhythm game called Osu at a decent level, then you would probably notice the difference. But if you're a normal user or an artist, I think it's very unlikely you'd be able to tell.
* **Pen displays:** Keep in mind that it is much more obvious to see pointer lag with the pen display - In my subjective evaluation, There is more variation in pointer lag between pen displays. The variation is not tremendous. If I had to put a number on it, I might say that among the best and worst tablets I've ever used, the difference in pointer lag might be 15%. Another pattern I've noticed that I have been unable to measure is that smaller pen displays tend to have less perceivable lag than larger pen displays. And as a reminder, all pen displays will have very visible pointer lag.

## Sources of pointer lag

Three things contribute to pointer lag:

* **Position smoothing/stabilization:** To reduce the effects of noise, which can cause jitter in the position detection of a pen, tablet firmware or drivers can introduce position smoothing or stabilization. The effect of these techniques is to introduce a little bit of pointer lag.
* **Latency:** And position data moves through different layers, from the device to the USB system of an operating system, to the tablet driver, to an operating system's input processing. and Finally to an application. Each layer adds a little bit of latency - A little bit of extra processing time - And It all adds up to more pointer lag.
* **Rates:** Not only does it take time for pen position data to move between those layers, the layers might send pen position data at different rates. And the different rates themselves can cause what you would perceive as pointer lag. Here's a great example. Your tablet might be sending pen position data at 300 times a second. But let's suppose you've misconfigured your pen display or monitor to have a refresh rate of 30 hertz - Instead of the normal 60 hertz. In this situation, that reduced refresh rate of the monitor will cause you to perceive the pointer lag as much greater, even though a 300 Hertz report rate from the tablet isn't really a high report rate and among the best for drawing tablets.

## Real vs. Perceived lag

**Real lag** is the actual time difference between when you make a physical move with the pen and when the computer finally recognizes the new position of the pen. You'll see this time delay as the increased distance that the pointer follows the physical tip of the pen as you move the pen faster.

**Perceived lag** Is what you feel the pointer lag is. As I mentioned in a previous example, you might have a tablet that has an incredibly frequent report rate, and the computer may know the position of the pen almost instantaneously, but because your display is set to a lower refresh rate, it can cause you to feel like there is a lot more pointer lag. because your eyes will perceive the lower refresh rate as choppier motion, and you will perceive that as more pointer-lag.

## Reducing pointer lag

You cannot eliminate pointer lag, and you really can't get rid of many of the sources of it. But there are probably a few places where you can change things to make a difference and at least improve your subjective experience.

### Display settings&#x20;

**Increase refresh rate:** If your display supports higher refresh rates (e.g., 144Hz), enabling it will reduce perceived lag.

### Hardware smoothing in tablets

Based on extensive original research by tablet expert Kuuube, here is what we know. You can see Kuuube's results in [his tablet buying guide for osu players](https://docs.google.com/spreadsheets/d/1DYVfiSpQqdpa4sWWYUALPmliOIuGyKog7B7LJJdmlhE/edit?gid=2077726645#gid=2077726645). Note that the behavior below applies to **stock firmware**; on select models, community tools and custom firmware can now disable hardware smoothing (see [Firmware hacking](../guides/customizing/firmware-hacking.md)).

* **Wacom**
  * **Wacom Intuos Pro:** These tablets do not apply firmware-level smoothing, resulting in very low latency.
  * **One by Wacom (CTL-472 and CTL-672):** These models do not perform firmware-level smoothing.
  * **Wacom Intuos (CTL-4100, CTL-4100WL, CTL-6100, CTL-6100WL):** These models do not perform firmware-level smoothing while pressing with the pen, but they do apply it while the pen is hovering. This will not affect most artists, but serious osu players may notice the transition.
* **Non-Wacom brands:** Based on the tablets Kuuube has tested, non-Wacom tablets tend to use hardware-level smoothing. For most artists, this will likely be imperceptible. But experienced tablet users or serious osu players may notice it.

### Driver options

* **OpenTabletDriver:** This third-party driver does not apply position smoothing by default. When I tried it with several Wacom tablets and compared the pointer lag against the Wacom driver, this is what I noticed:
  * **Intuos Pro:** Shows a noticeable reduction in lag, though tracking may become a bit noisier.
  * **Cintiq Pro:** Shows minimal improvement, perhaps 10% to 15%, because most of the lag is baked into the hardware firmware to compensate for display-induced noise.

### Application settings

* Applications cannot reduce pointer lag, as they are dependent on the data provided by the OS.
* However, some applications implement **position prediction**, which can hide pointer lag. Procreate on iPad does this very well. I am not sure which Windows applications do this.

## Measuring lag

The lag, meaning the visual separation you see, is not constant. It depends on speed. The faster the pen moves, the farther behind the pointer trails.

* **At rest:** Zero lag.
* **Slow movement:** Low lag.
* **Fast movement:** High lag.

## Research and future measurement

I am currently researching methods to objectively measure pointer lag and establish "lag curves" for various pen displays. This work began in early 2026.

## EMR vs. Apple Pencil (iPad)

Many people feel that their experience with the Apple Pencil has less perceived pointer lag compared to normal EMR-based drawing tablets.

I don't think, actually, that Apple's Pen and iPads have truly that much less pointer lag at all. But I do agree that most people might feel that way, and there is some truth behind it. Here are a few factors that might contribute to this:

* **Vertical integration:** Apple owns the entire hardware and software stack on an ipad and this allows them to optimize the pen experience. These optimizations may not be possible in a traditional desktop OS, even Mac OS, because the drawing tablet hardware is not owned by Microsoft or Apple, and neither is the driver.
* **Sensor proximity:**&#x20;
  * The Apple Pencil's active components are closer to the tip than in most EMR pens. The nearer distance potentially means that less position smoothing is required to deal with noise or jitter, and this might result in less pointer lag.&#x20;
  * Apple iPads also seem to have a very thin layer between the surface of the iPad and whatever tech they use to detect the Apple Pencil. This layer seems thinner than what is typically found in a normal pen display. And this reduced distance, again, could require less position smoothing to deal with noise and jitter and might decrease pointer lag.
* **Prediction algorithms:**&#x20;
  * iPads may use predictive tracking to "guess" where the pen will be, reducing the visual gap at the cost of slight inaccuracy during sudden direction changes.
  * This same predictive tracking may be used by applications such as Procreate. And I think because most, or at least many, iPad artists use Procreate, they tend to see this predictive tracking and have an overall sense that an iPad has less pointer lag than a normal drawing tablet.
  *
