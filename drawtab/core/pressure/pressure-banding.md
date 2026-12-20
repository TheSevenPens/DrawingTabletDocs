# Pressure banding

## Overview

Pressure banding features sudden dips or harsh transitions in pressure in very regular horizontal and vertical bands, especially when drawing at lower pressure. See also [Drawing at low pressure](drawing-low-pressure.md).

## Prevalence

Across the tablets I have tested, this is very rarely seen.

I have only encountered it in two 2023 Wacom One pen tablets (not the Wacom One pen displays):

* [Wacom One M (CTC-6110WL) and Wacom One S (CTC-4110WL) notes](../../catalog/drawtabs/wacom/wacom-one/wacom-ctcx110wl-notes.md)

I do not recommend buying those two tablets for this reason.

## Cause

* **Not an individual pen defect:** The banding pattern stayed in the exact same physical spots on the tablet when I swapped in a different compatible pen.
* I suspect it is a problem with the tablet's firmware in combination with the digitizer.
* **Not the same as skipping bands or EMI:** Pressure banding causes subtle, periodic dips in reported pressure across a regular grid, whereas a damaged digitizer causes dead/skipping bands where tracking drops out entirely (see [TSG: Skipping bands](../../troubleshoot/tsg-skipping-bands.md)), and electromagnetic interference (EMI) tends to cause irregular jitter or noise rather than a regular grid pattern.

## Examples

All the examples below are from the Wacom One M (CTC-6110WL) pen tablet that was released in 2023. With the original firmware (`v1.5.0.0`) of the tablet, significant pressure banding occurred. A later firmware update (`v1.7.0.0`) significantly reduced the effect, but did not eliminate it.

### Pressure to stroke width

Here are 7 strokes drawn in Krita on the CTC-6110WL.

<figure><img src="../../.gitbook/assets/pressure-banding-1.png" alt="Seven Krita strokes on a Wacom One M showing subtle periodic pinching in stroke width"><figcaption></figcaption></figure>

Even now, you may detect some regular pattern in the width of the strokes.

Looking carefully, you'll see that the strokes appear pinched in regular horizontal bands.

<figure><img src="../../.gitbook/assets/pressure-banding-2.png" alt="Close-up of strokes showing regular horizontal pinching bands"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/pressure-banding-3.png" alt="Annotated view highlighting the horizontal pressure banding intervals"><figcaption></figcaption></figure>

### Pressure to stroke opacity

The effect is more clearly shown when pressure controls opacity and you apply a little image processing.

You might be able to make out some banding in the original image.

<figure><img src="../../.gitbook/assets/pressure-banding-4.png" alt="Opacity-mapped strokes on a Wacom One M before contrast enhancement"><figcaption></figcaption></figure>

Performing some contrast enhancement makes it much more obvious.

<figure><img src="../../.gitbook/assets/pressure-banding-sample-1.png" alt="Contrast-enhanced opacity strokes showing clear regular horizontal pressure banding"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/pressure-banding-5.png" alt="Additional contrast-enhanced example showing horizontal and vertical pressure banding"><figcaption></figcaption></figure>

## What normal strokes should look like

These examples were created with a Wacom Intuos Pro Medium (2017) tablet.

<figure><img src="../../.gitbook/assets/pressure-banding-6.png" alt="Normal reference strokes on a Wacom Intuos Pro Medium without banding"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/pressure-banding-7.png" alt="Normal reference opacity strokes on a Wacom Intuos Pro Medium"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/pressure-banding-8.png" alt="Contrast-enhanced reference strokes on a Wacom Intuos Pro Medium showing smooth pressure transitions"><figcaption></figcaption></figure>

## Testing

Here is how I test for banding: [Measuring pressure banding](../../process/measuring/measuring-pressure-banding.md)
