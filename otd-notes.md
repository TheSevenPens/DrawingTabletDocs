# Notes on OpenTabletDriver

## Overview

As I've gotten a chance to use open tablet driver here are some notes I've collected that I think will be useful for you if you ever want to explore using it for yourself.

## Links

* [OpenTabletDriver](./)
* [Install OpenTabletDriver on Windows](otd-windows-install.md)
* [Install OpenTabletDriver on MacOS](otd-macos-install.md)

## Use the OTD discord to get help

* Join the OTD Discord server: [https://discord.gg/9bcMaPkVAR](https://discord.gg/9bcMaPkVAR)
* **DO** ask questions in the `#support-windows` channel.
* **DO NOT** ask for support via DMs.

## Your tablet manufacturer will not help with OTD

<mark style="color:red;">**Your tablet manufacturer WILL NOT help or support you in any way when you are using OpenTabletDriver instead of their own drivers.**</mark>

## Limitations of OpenTabletDriver

* Features that a typical driver has, but OTD does not.
  * OTD does NOT support touch input.
  * OTD does NOT support wireless or Bluetooth connections.
  * OTD does NOT support per-application configuration. All OTD settings are system-wide.
* Features that OTD did not have in the past, but has now.
  * Tablet wheels, dials, and rollers work on many tablets, starting with OTD `v0.6.7`. Not every tablet is supported yet. Check your tablet at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
  * Pen barrel rotation works on pens and tablets that support it, starting with OTD `v0.6.8`.
  * For other recent changes, see [OpenTabletDriver updates](otd-updates.md).
* Features that a typical driver has, and OTD does not have built-in, but for which you can use OTD plug-ins to achieve the same result.
  * OTD does not have a built in pressure curve, for that you should use an OTD plug-in like Slimy Scylla. [Pressure curves in OpenTabletDriver](pressure-curves-in-otd.md)

## **OpenTabletDriver on Windows**

OTD on Windows only works with apps that use **Windows Ink**, not **WinTab**. See [Windows Ink versus WinTab](otd-windows-ink-vs-wintab.md).

## Pen hover height

OTD does not limit how high above the tablet your pen is detected, so the hover height may be greater than with your manufacturer's driver. See [Pen hover height with OpenTabletDriver](otd-hover-height.md).
