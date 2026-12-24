# Community tablet drivers

## Overview

In 2026 I started seeing a wave of new community projects for drawing tablets.

* Some keep older Wacom hardware working on a current Mac.
* Others target a specific Huion, XP-Pen, or other tablet, or try a different way to process pen input.
* Several are new settings apps for an existing driver.

Keep in mind: A new app name doesn't necessarily mean there's a new driver underneath.

## My recommendation

For general use, I STRONGLY RECOMMEND that you use:

* Your tablet manufacturer's driver
* or [OpenTabletDriver](https://docs.sevenpens.com/opentabletdriver) (if it supports your tablet)
* or **OpenTabletArtist** - which is not a driver but is a friendlier UI on top of OpenTabletDriver if you are on Windows and don't want to learn the complexity of installing OpenTabletDriver

Why does OpenTabletDriver have this privileged place? Because it is a well established driver, whose devs are well known, and trusted.

## The list of projects

The full list of community drivers is in the [Software list in the DrawTabData Explorer](https://thesevenpens.github.io/DrawTabDataExplorer/software/drivers). There you can sort and filter by platform, target tablets, license and date, and each project has its own page with what it is built on, tech stack and AI-assistance details.

The list covers:

* Projects built on an existing driver: front-ends, forks, ports and patches of another project. These are not new drivers.
* Independent drivers that do their own tablet input handling.
* Older projects such as Hawku TabletDriver, [TabletMagic](tabletmagic.md), Linux Wacom and DIGImend.
