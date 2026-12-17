# About OpenTabletArtist

## Summary

OpenTabletArtist (OTA) is an alternative user experience for OpenTabletDriver (OTD) that prioritizes the needs of artists.

* It lets you get productive quickly
* It actively configures OTD for you
* It adds features OTD is missing

OTA was built with Claude and Codex.

## Key features OTA adds

* Much friendlier UX
* Will download and install most prerequisites for you, such as the VMulti driver and the Windows Ink plugin. The exception is the .NET 10 runtime, which you install before you run OTA (see [Install](get-started/install.md)).
* You don't need to know anything about Windows Ink, VMulti, Plug-ins, etc.
* Integrated health check system lets you know if anything is misconfigured or not installed. If something is wrong, it usually takes a single click to fix it.
* Calibration for pen displays
* Pressure curve and pressure smoothing with a drawing test area
* Position smoothing, with a preview that shows your stroke before and after
* A new tablet is mapped to your main display as soon as you plug it in
* A live 3D view of how you're holding your pen, with its tilt and rotation
* Scribble - a mini drawing app to try out the settings
* Much simpler UX to configure the pen buttons
* Presets you can load from the Presets page, from the tray menu, or with a hotkey
* Default settings, for starting over with every tablet
* A display toggle: one shortcut moves your tablet through the displays you choose, in your order
* Configurable hotkeys, including one for each preset
* Theming: Light, Dark, Sakura, and Custom (experimental)

## Limitations

* Platforms - OTA is currently Windows only.
* Scenario - OTA is for artistic use. If you intend to play osu, then OTA may not be the right tool for you
* No per-app settings

## How OTA Works

OTA is another user interface that talks to the OpenTabletDriver daemon, which is the actual tablet driver.

## FAQ

* **Q: Is OTA vibe-coded?** YES. Remember that OTA is just a user interface. The driver it uses is OTD which is NOT vibe-coded.
* **Q: Is OTA part of the OTD project?** No. OTA is a completely separate project.
* **Q: Are you working on a MacOS version?** Yes, once OTA works well on Windows I will adjust it to work on MacOS.
* **Q: Why was OTA created?** Two reasons (1) To make it easy for me personally to install and configure OTA and (2) to explore ideas in how to improve the experience of tablet drivers.
* **Q: Which tablets does it support?** Any tablets that OTD supports.
* **Q: Where should I ask questions about OTA?** See [Asking for Help](get-help/help.md)

## Feedback

Submit bug reports and suggestions on the [GitHub issue tracker](https://github.com/TheSevenPens/OpenTabletArtist/issues).
