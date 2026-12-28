# Firmware hacking

## Overview

{% hint style="danger" %}
**WARNING: I DO NOT RECOMMEND TRYING TO MODIFY THE FIRMWARE OF YOUR TABLET.**

Don't do it.
{% endhint %}

## Timeline

For a very long time, some people have wanted to modify the firmware of tablets to modify their behavior. And for a long time attempts to modify the firmware have ended up in bricked tablets.

In September 2026 we saw significant developments in this area that have made firmware modifications possible and vastly reduced the chances of bricking the device.

## Firmware hacking for osu! players

For a long time, Haiku players have wanted to have much higher report rates for drawing tablets.&#x20;

And finally, in 2026, with these new firmware hacking projects, they have finally been able to achieve this dream.

Currently, I think about several thousand people have successfully modified their tablet firmware and have achieved high refresh rates, going into the 500 to 1000 hertz range, depending on the tablet.

And to be clear, I'm not a player of Opus, so I can't comment on how much this has helped their gameplay, but it seems like they comment very favorably upon the improvement.

Besides an increased report rate, there are some other benefits of custom firmware for OSU players. For example, latency can be decreased because this firmware can disable the built-in hardware smoothing of the drawing tablet.

Sometimes this framework comes with trade-offs, like much poor pressure sensitivity, or problems with tilt, or actually problems towards the edges of the digitizer. But these problems tend not to affect OSU players. This is because they do not need pressure or tilt to play Osu. And also they tend to play with much smaller active areas that aren't usually anywhere near the edges of the digitizer.

More here: [Ultra-high report rates](../advanced/ultra-high-report-rates.md) and [osu! recommendations](../../recs/scenario-recs/osu-recs.md).

## Firmware hacking for artists

Unfortunately for artists, there isn't any real benefit yet.

Here are the results of my experimentation in October of 2026. First, yes, I was able to achieve very high report rates all the way up to 1000 hertz.

Having said that, what I discovered is that if you're using a drawing application like Krita, which has a very advanced brush engine and is capable of generating very beautiful strokes in the first place, moving up from 200 hertz to 1000 hertz doesn't provide a noticeable improvement in the strokes in almost every case I tried.It is probably true that I could construct a very specific situation where the improvement would be visible, but I'd have to be trying to do that as opposed to just drawing normally.

The more serious problem is that, at least at the time of my testing, pressure is not handled as well.What I noticed in the firmware that I tried was that even though I was able to get pen reports up to 1000 hertz, the pressure scan rate wasn't anywhere near that high. And in fact, it was much less than before I used the custom firmware. And intuitively, this makes sense because there is kind of a budget for how much data can be sent from the pen to the tablet. And if much more of that budget is going to sending more pen position data, then that results in less of the budget being able to be used for sending pen pressure data. At the very least, that is my analogy for what is going on. What I found is that the pressure data arrives at such a low rate that it ends up making pressure-sensitive strokes quite ugly, much uglier than before the custom firmware was used.

So the current state, as I experienced it for 2026, is that this custom format is not going to be helpful for two reasons:

* First, it doesn't make your typical strokes look any better.
* And second, it can actually make your pressure-sensitive strokes look much worse.

So for now, I think artists will have to be content with the stock firmware in their tablets. But sometime in 2027, I'll probably revisit this topic, and then we'll see if this is a viable alternative for people.

## Firmware hacking projects

There are two primary projects that involve firmware hacking:&#x20;

* **`tabletvit`** — [files.shav.it/osu/tablet/](https://files.shav.it/osu/tablet/) ([beta](https://files.shav.it/osu/tablet_beta/))
* **`xstarry`** — [xstarry.dev/firmware](https://xstarry.dev/firmware)
  * NOTE: This was, as far as I know, the first successful wacom firmware hacking project.

I have used Shavit's firmware, but I have not specifically tried Starry's firmware yet.&#x20;

Community members have also created custom firmware projects for a few non-Wacom budget tablets (such as the Gaomon S620, Huion H420X, and XP-Pen Deco 01 V3), though support and stability vary widely by model.

## Resources

* [https://tablets.tokken.pl/](https://tablets.tokken.pl/)

## Related

* [Firmware](../advanced/firmware.md)
* [Ultra-high report rates](../advanced/ultra-high-report-rates.md)
* [Using a drawing tablet with osu!](../gaming/using-drawtabs-with-osu.md)
* [osu! recommendations](../../recs/scenario-recs/osu-recs.md)
