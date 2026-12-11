# Pen hover height with OpenTabletDriver

## Overview

This page explains how high above the tablet your pen is still detected when you use OpenTabletDriver (OTD), and how to limit it.

## Pen hover height

By default, OTD **has no restriction on the hover height of your pen**. Most drivers impose an artificial limit of about 10mm for a pen. But you'll often find with OTD that the hover height is increased substantially.

The maximum hover height is dependent on the specific model of tablet involved. For example with a Wacom Intuos Pro (PTH-860) my hover height goes from 10mm with the Wacom Driver to 20mm with Open Tablet driver.

## Limiting the hover height

You can install a plug-in to control the hover height and have whatever limit you want. One such plug-in is **Hover Distance Limiter**, available in the OTD **Plugin Manager**.

## Related topics

* [Notes on OpenTabletDriver](otd-notes.md)
* [Install OpenTabletDriver on Windows](otd-windows-install.md)
* [Install OpenTabletDriver on macOS](otd-macos-install.md)
