# Limitations of OpenTabletDriver

## Overview

OpenTabletDriver (OTD) does not do everything a manufacturer's tablet driver does. This page lists what it can and cannot do.

## Limitations

* Features that a typical driver has, but OTD does not.
  * OTD's standard output modes do NOT support touch input. On some tablets, touch may be handled by the operating system or by a plugin with a limited touch mode, depending on the exact model.
  * OTD does NOT support Bluetooth connections. Tablets connected through a USB wireless dongle have partial support.
  * For what works on your exact model, check [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
  * OTD does NOT support per-application configuration. All OTD settings are system-wide.
* Features that OTD did not have in the past, but has now.
  * Tablet wheels, dials, and rollers work on many tablets, starting with OTD `v0.6.7`. Not every tablet is supported yet. Check your tablet at [https://opentabletdriver.net/Tablets](https://opentabletdriver.net/Tablets).
  * Pen barrel rotation, starting with OTD `v0.6.8`, on pens and tablets that support it. Whether your apps receive it depends on the output mode:
    * Windows: the **Windows Pen Pointer** output mode sends rotation. The **Windows Ink** (VMulti) output mode does not.
    * Linux: the **Artist Mode** output sends rotation.
    * macOS: the standard macOS output in OTD `v0.6.8.1` does not send rotation.
    * This is based on reading the OTD and plugin source code. It has not been tested with real hardware yet.
  * For other recent changes, see [OpenTabletDriver updates](otd-updates.md).
* Features that a typical driver has, and OTD does not have built-in, but for which you can use OTD plug-ins to achieve the same result.
  * OTD does not have a built in pressure curve, for that you should use an OTD plug-in like Slimy Scylla. [Customize pressure curves with OpenTabletDriver](pressure-curves-in-otd.md)

## Related topics

* [OpenTabletDriver vs manufacturer drivers](otd-vs-manufacturer-drivers.md)
* [OpenTabletDriver updates](otd-updates.md)
