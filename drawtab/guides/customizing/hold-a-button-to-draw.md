# Hold a button to draw (touch without clicking)

## Overview

Normally, a drawing tablet moves the pointer while the pen [hovers](../../core/hover/) above the surface, and clicks or starts drawing the moment the pen tip touches the tablet.

Some users want a different workflow:

* **Touching the tablet** with the pen tip only moves the pointer (no click, no drag, no ink).
* **Holding a button** while touching the tablet clicks and draws normally, ideally with full pen pressure.

Most people who ask for this want to hold a **pen barrel button**, though a few ask for a **tablet ExpressKey** (for the non-drawing hand) or a **toggle** rather than holding a button down.

### Why people want this

This request comes up regularly across drawing tablet communities, most often from screenless pen tablet users:

* **Beginners adjusting to a screenless tablet** who find it hard to hover steadily while looking at the monitor and want tactile contact with the surface to aim before starting a stroke.
* **Math and note-taking users** who want to know exactly where the next stroke will land before committing to it.
* **Mouse-replacement users** who accidentally touch the tablet while moving the pointer and trigger unwanted clicks or drag-and-drop operations.
* **Users with unsteady or shaky hands** who struggle to keep the nib floating in the hover zone without touching down.

## Not supported in vendor drivers or stock OpenTabletDriver

### Manufacturer drivers (Wacom, Huion, XP-Pen)

Vendor drivers do not have a built-in "hold a button to draw" mode that cleanly gates pen pressure behind a button. Users typically try two partial workarounds, both with real limitations:

* **Disabling the pen tip and binding a button to Click:** Some drivers (such as Wacom Center, where the pen tip can be set to **Disabled** and a button set to **Click** with **Click & Tap** mode) can approximate this. However, behavior varies across drawing apps depending on Windows Ink vs. WinTab settings (for example, Krita, Clip Studio Paint, and Photoshop can override or ignore it), and lifting the pen before releasing the Click button can leave a 0-pressure click active.
* **Raising the initial activation force (IAF):** Shifting the lower-left point of the pressure curve to the right ignores very light contact so you can rest the nib more easily (see [Raising IAF](raising-iaf.md)). This helps with accidental light touches, but it does not cleanly separate aiming from drawing and forces you to press noticeably harder for normal strokes.

### OpenTabletDriver (default)

Stock [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) does not support this out of the box either. You can unbind the pen tip so touching the tablet does not click, but binding a pen button to Tip or Click runs into several issues:

* On Windows Pen Pointer, contact is driven by pressure rather than the tip binding.
* On Windows Ink or mouse output, pressing the button while hovering can click even when the pen is not touching the tablet.
* With drag bindings, lifting the pen before releasing the button can leave the click held down.

## How to enable it: OpenTabletArtist (experimental)

{% hint style="info" %}
As of December 2026, the latest version of [OpenTabletArtist](https://docs.sevenpens.com/opentabletartist) (v0.90.0+) includes an **experimental** **Hold a button to draw** feature. Because it is experimental, it may change or be removed in a future release based on user feedback.
{% endhint %}

If you want this behavior on Windows and your tablet is supported by OpenTabletDriver / OpenTabletArtist, you can enable **Hold a button to draw** per tablet under **Pen > Buttons** in OpenTabletArtist:

* **Touching the tablet** only moves the pointer - it behaves like hovering, with no click and no pressure.
* **Holding the chosen pen barrel button** while touching the tablet clicks and draws normally with full pressure sensitivity. If you press the button while the pen is already touching the tablet, the stroke starts right away.
* **Works across output modes**, including Windows Ink, Windows Pen Pointer, and mouse mode, without clicking while hovering or leaving a click stuck when you lift the pen.
* **The chosen button's own binding is temporarily suppressed** while the feature is on (shown greyed out in the UI) and automatically returns when you turn the feature off.
* **Safety reminder:** Because a gated pen can feel "broken" if you forget the setting is on, OpenTabletArtist displays an indicator in the Pen and test views and adds a notice on the **Health** page with a one-click **Turn off** button.

### Current limitations and trade-offs

* **Pen barrel buttons only (for now):** Tablet ExpressKeys cannot yet be used as the gate button.
* **Hold only (for now):** You must hold the button for the duration of each stroke; there is no toggle mode yet.
* **Eraser end:** The eraser end also requires holding the chosen button while the feature is enabled.
* **Ergonomics:** Experienced tablet users often note that squeezing a pen barrel button continuously while drawing can cause finger fatigue and make smooth pressure control harder. For long drawing sessions, learning to hover is still worth trying, though button-gated drawing can be a helpful bridge or a good fit for mouse-replacement and note-taking workflows.

For setup details, see [OpenTabletArtist - pen buttons tab](https://docs.sevenpens.com/opentabletartist/use-ota/pen/buttons-tab#hold-a-button-to-draw). Feedback on this experimental feature is tracked in [OpenTabletArtist issue #471](https://github.com/TheSevenPens/OpenTabletArtist/issues/471).

## Community discussions

Below are Reddit threads where users asked for this behavior or ran into the same underlying hover-vs-click problem.

### Direct requests

* [**r/XPpen - Is there a way to disable drawing being tip pressure activated?**](https://www.reddit.com/r/XPpen/comments/1p3o9pz/is_there_a_way_to_disable_drawing_being_tip/) 2025-11-22
  * *XP-Pen Deco 01 V3.* OP wanted to use the tablet like a mouse - move the cursor around and hold one of the pen buttons to draw - and could not find a way to turn off tip-contact drawing in XP-Pen's driver. Later turned to OpenTabletDriver to unbind the tip.
* [**r/wacom - Question about Wacom tablets and pen/button behavior**](https://www.reddit.com/r/wacom/comments/1wz6fqc/question_about_wacom_tablets_and_penbutton/) 2026-10-07 (cross-posted to [**r/drawingtablet - Question about Wacom tablets and pen/button behavior**](https://www.reddit.com/r/drawingtablet/comments/1wz6gni/question_about_wacom_tablets_and_penbutton/) 2026-10-07)
  * *Considering a Wacom Intuos S/M.* OP wanted pen contact to move the cursor without drawing, and to hold a tablet ExpressKey assigned to left-click to draw. Commenters tested Wacom's partial workaround (disabling the pen tip and assigning Click to a button) and documented its caveats: Photoshop needed WinTab instead of Windows Ink, Krita and Clip Studio Paint needed their tablet API settings adjusted, and lifting the pen before releasing the button left a 0-pressure click active.
* [**r/wacom - How to switch on/off pen's tip click functionality with a button**](https://www.reddit.com/r/wacom/comments/y3q9g9/how_to_switch_onoff_pens_tip_click_functionality/) 2022-10-14
  * *Wacom Intuos BT S (CTL-4100WL).* OP used mouse mode and wanted to drag the pen on the tablet surface without clicking, using a pen button to toggle clicking on and off. Raising the pressure curve helped only partially; a later commenter shared the Wacom workaround of setting Tip to Disabled, the lower button to Click, and Pen Button Mode to Click & Tap.
* [**r/wacom - (Intuos Pro M) Can you set up the pen to navigate touching the tablet (ie without hovering)?**](https://www.reddit.com/r/wacom/comments/10z2aa5/intuos_pro_m_can_you_set_up_the_pen_to_navigate/) 2023-02-10
  * *Wacom Intuos Pro M.* Wanted to glide the pen along the surface to move the cursor and use buttons to click. A commenter who tried OpenTabletDriver for this ran into OTD's limitation trying to bind a pen button to click after suppressing tip clicks.
* [**r/XPpen - Use pen as mouse instead of like touch screen?**](https://www.reddit.com/r/XPpen/comments/17ussh2/use_pen_as_mouse_instead_of_like_touch_screen/) 2023-11-14
  * *XP-Pen Deco 01 V3 (used for writing math on Windows).* OP found that immediate tip-contact clicking made it hard to know where strokes would begin and asked how to make the pen operate like a mouse - move the cursor, then hold a button to draw.

### Closely related posts

* [**r/wacom - Using pen instead of mouse for everything - how to prevent accidental drag'n'drop?**](https://www.reddit.com/r/wacom/comments/1fv9qun/using_pen_instead_of_mouse_for_everything_how_to/) 2024-10-03
  * Using a Wacom pen as a daily mouse replacement; accidentally touching the surface while moving caused unwanted file/folder drag-and-drop, leading OP to consider moving left-click from the pen tip to a button.
* [**r/huion - Huion 420**](https://www.reddit.com/r/huion/comments/dve6qt/huion_420/) 2019-11-12
  * Asked whether the pen could just move the cursor while pen buttons acted as left/right click so you only draw when holding a button; after being told you don't have to hold a button to draw, OP replied *"that's kinda how i wish it worked :("*.
* [**r/drawingtablet - I struggle to hold the nib in the air without touching the tablet. My hands are a little shaky. Are there any tablets that work differently than most?**](https://www.reddit.com/r/drawingtablet/comments/1xrtevo/i_struggle_to_hold_the_nib_in_the_air_without/) 2026-11-09
  * *Gaomon M10K2018.* Same physical difficulty hovering steadily without accidentally touching the tablet; replies suggested grip/posture adjustments and raising IAF via the pressure curve as the closest standard workaround.

## Related pages

* [Controlling the pen tip behavior](controlling-pen-tip-behavior.md)
* [Disabling pen pressure](../../core/pressure/disable-pen-pressure.md)
* [Raising IAF](raising-iaf.md)
* [Replacing mouse with a drawing tablet](../../basics/scenarios/replacing-mouse.md)
* [Hover](../../core/hover/)
