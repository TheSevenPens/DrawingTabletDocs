# Limitations of OpenTabletDriver

## Overview

OpenTabletDriver (OTD) does not do everything a manufacturer's tablet driver does. This page lists what it can and cannot do.

## Limitations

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

## Related topics

* [OpenTabletDriver vs manufacturer drivers](otd-vs-manufacturer-drivers.md)
* [OpenTabletDriver updates](otd-updates.md)
* [Notes on OpenTabletDriver](otd-notes.md)
