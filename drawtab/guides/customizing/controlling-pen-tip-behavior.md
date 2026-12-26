# Controlling the pen tip behavior

## Overview

Typically, when you press down with your pen and touch the tablet, it will be interpreted as a "click" action, just as if you left-clicked with a mouse.

However, in some rare circumstances, and depending on the tablet, brand, and driver, you MIGHT be able to modify the behavior to a slight degree.

## What customizations are possible

* Sometimes you can enable or disable the clicking of the tip
* I don't know of any way to assign the tip to perform some other behavior when pressed. For example, no way for the tip to be assigned to the SHIFT key or something.

## Instructions

{% tabs %}
{% tab title="Wacom" %}
In Wacom Center (or Wacom Tablet Properties), you can select your pen's **Tip** assignment and change it from **Click** to **Disabled**. This stops the pen tip from clicking or drawing, though behavior can vary across drawing apps depending on Windows Ink vs. WinTab settings.
{% endtab %}

{% tab title="XP-Pen" %}
In the XP-Pen driver, you can only disable the tip.

In the driver, press the gear icon and you can disable the tip by checking the box that says **disable pressure**.
{% endtab %}

{% tab title="Huion" %}
The Huion driver lets you disable clicking.

In the Driver UI it is a little confusing though. The tip is shown as being in one of two states: valid and invalid.

The default is valid and this means the pen works normally.

The invalid setting disables clicking.
{% endtab %}
{% endtabs %}

## Related

* If you want touching the tablet to move the pointer without clicking, and only click or draw while holding a pen button, see [Hold a button to draw](hold-a-button-to-draw.md).
