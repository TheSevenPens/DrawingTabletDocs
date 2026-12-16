# Pen tilt

## Introduction

Almost all drawing tablets can detect the tilt of the pen. Tilt support for drawing tablets usually ranges from 0 degrees to 60 degrees.

Tilt is described by two angles: **tilt elevation** (also called **altitude**) and **tilt azimuth**.

* **elevation** (also called altitude) = "how much the pen leans over"
* **azimuth** = "the direction of the lean — like north, west, or northwest"

<figure><img src="../../.gitbook/assets/image (2).png" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/tilt-1.png" alt=""><figcaption></figcaption></figure>

This video demonstrates tilt. I highly recommend that you watch it.

{% embed url="https://www.youtube.com/watch?v=O9cMFehZnsI" %}

## How tilt is used in drawing applications

Using tilt in an application involves letting tilt azimuth or tilt elevation affect properties of a brush.

### Tilt elevation to size

A common use is to let tilt elevation control the width of the stroke. So leaning the pen over increases the width of the stroke.

For example, below is a stroke I drew with Krita. I configured the brush to ignore pressure entirely, but to let the tilt elevation control the width of the brush. As I drew from left to right, I started with the pen very perpendicular and gradually started tilting the pen.

<figure><img src="../../.gitbook/assets/pen-tilt-3.png" alt=""><figcaption></figcaption></figure>

### Tilt azimuth to rotation

Typically this means the direction of the tilt controls the rotation of the brush tip (for example, turning a flat or calligraphic brush tip as you change which way the pen leans).

## Which tablets support tilt

The vast majority of modern drawing tablets support tilt.

It's easier to list the modern tablets that do not support tilt:

* Wacom One by Wacom Small (CTL-472)
* Wacom One by Wacom Medium (CTL-672)
* Wacom Intuos Medium (CTL-6100 & CTL-6100WL)
* Wacom Intuos Small (CTL-4100 & CTL-4100WL)
* Huion Frego S (L310)

## Do you need tilt support?

For some people tilt is critical and for others, it is not useful at all. It strongly depends on what they are doing.

| Scenario                                    | Is tilt useful? | Notes                                                    |
| ------------------------------------------- | --------------- | -------------------------------------------------------- |
| Whiteboarding                               | Not useful      | It's rare for whiteboarding apps to even support tilt.   |
| Taking notes                                | Not useful      | It's rare for note-taking apps to even support tilt.     |
| Educational videos                          | Not useful      |                                                          |
| Digital painting with natural media brushes | Can be useful   | Some artists require it.                                 |
| Line art                                    | Can be useful   | Many people create line art without using tilt features. |

## Technical details

You don't need to know these details. If you are curious about how an EMR tablet detects pen tilt, see [EMR tilt detection](../../tech/emr/emr-tilt-detection.md).

## Tilt elevation range

* The standard range for tilt elevation is ±60 degrees in both the X and Y directions.
* I don't know of any tablets that support a wider range.
* Some very old tablets have a slightly narrower range.

## Tilt support in applications

See: [Using tilt in apps](../../guides/customizing/using-tilt.md)

## Tilt effect on pen tracking accuracy (tilt compensation)

To calculate the pen location, the tablet must account for its tilt. This process is called **tilt compensation**. Remember: no tablet has perfect tilt compensation. You might see some deviation at extreme tilt angles. This is normal.

See [tilt compensation](tilt-compensation.md)

## Disabling tilt

You may not always want to have tilt affect your drawing. It is possible in some cases to disable it. More here: [Turning tilt off](../../guides/customizing/using-tilt.md#turning-tilt-off)
