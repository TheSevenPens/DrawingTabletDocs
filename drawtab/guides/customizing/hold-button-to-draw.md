# Hold a button to draw

## Overview

Some tablet users, especially those who are new to tablets, want the tablet to behave a certain way. This document is going to explain what it is they want, how it differs from the normal behavior of a tablet, and if it's even possible to get the behavior they want.

**The normal tablet behavior**

If the tip of the pen makes contact with the tablet, it will register pressure, and this will count as either a click or a drag or draw, depending on the application you're in. This is the way all drawing tablets behave.

**The behavior some people want**

What some people want is that any clicking or drawing will only happen with a pen if they are also holding down a button.

**Is it possible?**

* Yes, it is possible, but you have to be using a special tablet driver or a customized tablet driver.
* However, no manufacturer tablet driver offers this feature. So in practice, the answer is actually no.

### Why people want this

While this is not a super popular request, it does come up often enough in online forums. Based on what I've seen, here are some common reasons it gets brought up.

* **Beginners adjusting to a screenless tablet** - They find it hard to hover the pen in a steady way, especially as they're looking at a monitor. And they really want that tactile feedback as the pen makes contact with the tablet, because it helps them aim their stroke.
* **Note-takers** - They want to know exactly where the next stroke will land before committing to it.
* **People who want to use their pen like a mouse** - With the normal tablet behavior, they accidentally touch the tablet, and this will trigger an unwanted click or a drag and drop operation or unwanted strokes in a painting program.
* **Users with unsteady or shaky hands** - They struggle to keep the nib floating in the hover zone without touching down.

## Manufacturer drivers do not have this feature

These drivers simply do not have the feature to enable this. It's certainly technically possible, but they just don't implement it for whatever reason.

There are some workarounds people try, but they come with some real limitations.

* **Disabling the pen tip and binding a button to Click:** Some drivers (such as Wacom Center, where the pen tip can be set to **Disabled** and a button set to **Click** with **Click & Tap** mode) can approximate the behavior that people want. However, it seems that depending on the application or the operating system, this may not be effective in giving people what they desire. For example, the setting might be ignored in some cases.
* **Raising the initial activation force (IAF):** Shifting the lower-left point of the pressure curve to the right ignores very light contact so you can rest the nib more easily (see [Raising IAF](raising-iaf.md)). This helps with accidental light touches, but it does not cleanly separate aiming from drawing and forces you to press noticeably harder for normal strokes.

## OpenTabletDriver

Stock [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) does not support this out of the box either.&#x20;

### Workarounds don't solve it

You can unbind the pen tip so touching the tablet does not click, but binding a pen button to Tip or Click runs into several issues:

* On Windows Pen Pointer, contact is driven by pressure rather than the tip binding.
* On Windows Ink or mouse output, pressing the button while hovering can click even when the pen is not touching the tablet.
* With drag bindings, lifting the pen before releasing the button can leave the click held down.

## OpenTabletArtist&#x20;

{% hint style="info" %}
As of December 2026, the latest version of [OpenTabletArtist](https://docs.sevenpens.com/opentabletartist) (v0.90.0+) includes an **experimental** **Hold a button to draw** feature. Because it is experimental, it may change or be removed in a future release based on user feedback.
{% endhint %}

If you want this behavior on Windows and your tablet is supported by OpenTabletDriver / OpenTabletArtist, you can enable **Hold a button to draw** per tablet under **Pen > Buttons** in OpenTabletArtist.

For setup details, see [OpenTabletArtist - pen buttons tab](https://docs.sevenpens.com/opentabletartist/use-ota/pen/buttons-tab#hold-a-button-to-draw). Feedback on this experimental feature is tracked in [OpenTabletArtist issue #471](https://github.com/TheSevenPens/OpenTabletArtist/issues/471).

## Community discussions

Below are Reddit threads where users asked for this behavior or ran into the same underlying hover-vs-click problem.

### Direct requests

* [**r/XPpen - Is there a way to disable drawing being tip pressure activated?**](https://www.reddit.com/r/XPpen/comments/1p3o9pz/is_there_a_way_to_disable_drawing_being_tip/) 2025-11-22
  * _XP-Pen Deco 01 V3._ OP wanted to use the tablet like a mouse - move the cursor around and hold one of the pen buttons to draw - and could not find a way to turn off tip-contact drawing in XP-Pen's driver. Later turned to OpenTabletDriver to unbind the tip.
* [**r/wacom - Question about Wacom tablets and pen/button behavior**](https://www.reddit.com/r/wacom/comments/1wz6fqc/question_about_wacom_tablets_and_penbutton/) 2026-10-07 (cross-posted to [**r/drawingtablet - Question about Wacom tablets and pen/button behavior**](https://www.reddit.com/r/drawingtablet/comments/1wz6gni/question_about_wacom_tablets_and_penbutton/) 2026-10-07)
  * _Considering a Wacom Intuos S/M._ OP wanted pen contact to move the cursor without drawing, and to hold a tablet ExpressKey assigned to left-click to draw. Commenters tested Wacom's partial workaround (disabling the pen tip and assigning Click to a button) and documented its caveats: Photoshop needed WinTab instead of Windows Ink, Krita and Clip Studio Paint needed their tablet API settings adjusted, and lifting the pen before releasing the button left a 0-pressure click active.
* [**r/wacom - How to switch on/off pen's tip click functionality with a button**](https://www.reddit.com/r/wacom/comments/y3q9g9/how_to_switch_onoff_pens_tip_click_functionality/) 2022-10-14
  * _Wacom Intuos BT S (CTL-4100WL)._ OP used mouse mode and wanted to drag the pen on the tablet surface without clicking, using a pen button to toggle clicking on and off. Raising the pressure curve helped only partially; a later commenter shared the Wacom workaround of setting Tip to Disabled, the lower button to Click, and Pen Button Mode to Click & Tap.
* [**r/wacom - (Intuos Pro M) Can you set up the pen to navigate touching the tablet (ie without hovering)?**](https://www.reddit.com/r/wacom/comments/10z2aa5/intuos_pro_m_can_you_set_up_the_pen_to_navigate/) 2023-02-10
  * _Wacom Intuos Pro M._ Wanted to glide the pen along the surface to move the cursor and use buttons to click. A commenter who tried OpenTabletDriver for this ran into OTD's limitation trying to bind a pen button to click after suppressing tip clicks.
* [**r/XPpen - Use pen as mouse instead of like touch screen?**](https://www.reddit.com/r/XPpen/comments/17ussh2/use_pen_as_mouse_instead_of_like_touch_screen/) 2023-11-14
  * _XP-Pen Deco 01 V3 (used for writing math on Windows)._ OP found that immediate tip-contact clicking made it hard to know where strokes would begin and asked how to make the pen operate like a mouse - move the cursor, then hold a button to draw.

### Closely related posts

* [**r/wacom - Using pen instead of mouse for everything - how to prevent accidental drag'n'drop?**](https://www.reddit.com/r/wacom/comments/1fv9qun/using_pen_instead_of_mouse_for_everything_how_to/) 2024-10-03
  * Using a Wacom pen as a daily mouse replacement; accidentally touching the surface while moving caused unwanted file/folder drag-and-drop, leading OP to consider moving left-click from the pen tip to a button.
* [**r/huion - Huion 420**](https://www.reddit.com/r/huion/comments/dve6qt/huion_420/) 2019-11-12
  * Asked whether the pen could just move the cursor while pen buttons acted as left/right click so you only draw when holding a button; after being told you don't have to hold a button to draw, OP replied _"that's kinda how i wish it worked :("_.
* [**r/drawingtablet - I struggle to hold the nib in the air without touching the tablet. My hands are a little shaky. Are there any tablets that work differently than most?**](https://www.reddit.com/r/drawingtablet/comments/1xrtevo/i_struggle_to_hold_the_nib_in_the_air_without/) 2026-11-09
  * _Gaomon M10K2018._ Same physical difficulty hovering steadily without accidentally touching the tablet; replies suggested grip/posture adjustments and raising IAF via the pressure curve as the closest standard workaround.

## Related pages

* [Controlling the pen tip behavior](controlling-pen-tip-behavior.md)
* [Disabling pen pressure](../../core/pressure/disable-pen-pressure.md)
* [Raising IAF](raising-iaf.md)
* [Replacing mouse with a drawing tablet](../../basics/scenarios/replacing-mouse.md)
* [Hover](../../core/hover/)
