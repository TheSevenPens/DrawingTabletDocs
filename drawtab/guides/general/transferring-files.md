# Transferring files between devices

## Overview

These days we may be doing our digital art on multiple devices. For example, we could be working most of the day on our desktop computer and then want to continue our work on a laptop or on a mobile device like an iPad or Samsung Galaxy Tab.

To make this work, we need to make sure our digital art files are available on these devices. There are different options, each with its own advantages and disadvantages.

This document covers several options that I am familiar with or have used.

{% hint style="warning" %}
**Sync is not a backup.** Every sync service below also syncs accidental deletions and overwrites across all connected devices. Always keep a separate versioned backup of important artwork.
{% endhint %}

## Cloud-based sync

This method involves a "cloud-based drive" - a folder that lives in the cloud and is synced across your devices.

Popular options include:

* Google Drive
* Microsoft OneDrive
* iCloud Drive (especially convenient between Mac and iPad)
* Dropbox

*Tips for large art files:*

* Save and close your project file (`.clip`, `.psd`, `.kra`), and wait for cloud sync to finish uploading and downloading before opening it on another device - editing the same file simultaneously on two devices can create conflicted copies.
* Mark your main art folder **"Always keep on this device"** (to avoid OneDrive Files On-Demand, iCloud "Optimize Mac Storage," or Google Drive streaming leaving online-only placeholders that fail or stall when opened offline).
* On **iPad**, some apps (most notably Procreate) keep projects inside the app's own private storage rather than in a synced folder, so you will need to export/import through the Apple Files app.

## Direct file transfer (local network and nearby sharing)

If you're looking for an easy way to send files between devices without signing up for an account or cloud storage, there are a few great options.

My favorite cross-platform option over a local network is **LocalSend** ([https://localsend.org/](https://localsend.org/)):

* It is free and open-source.
* It is very popular.
* It works across many operating systems (Windows, macOS, Linux, Android, iOS/iPadOS).
* It is fast on a good local Wi-Fi or wired network.
* It is very simple to use.

For nearby sharing within an ecosystem, **AirDrop** (built into macOS / iPadOS / iOS, and works directly without joining the same Wi-Fi network) and **Quick Share** (built into Android; available as a separate Google app install on Windows) are also very convenient.

## USB flash drive or external SSD

For very large multi-gigabyte files (like huge PSDs, animations, or 3D projects), a fast USB-C flash drive or external SSD is often the fastest zero-setup option, limited only by the drive and USB port speed.

* **Formatting as exFAT** works across Windows, macOS, Linux, iPadOS, and many modern Android devices (note: **back up the drive before formatting - formatting erases all data on it**).
* Because exFAT has no journaling, **always eject the drive safely** before unplugging it.
* Check device quirks before relying on a drive: iPadOS requires a single data partition, some external SSDs draw more power than a phone or tablet can supply without a powered hub, and older Android kernels may not support exFAT. Test with a disposable file first.

## NAS-based shared folders

Most home **NAS** (network-attached storage) devices offer "shared folders" (typically over **SMB**) that computers, iPads (via the Files app), and Android devices on your home or workplace network can access directly given the right permissions.

## NAS-based sync

Effectively this is like a "Google Drive," except your devices sync with your own NAS rather than a third-party cloud. This keeps your data in your hands.

Some NAS devices offer their own "drive" software. I use a Synology NAS with Synology Drive.

## Peer-to-peer and folder sync

Peer-to-peer sync works like other sync methods - except there isn't a central cloud server or NAS. Files are synced directly between participating devices.

* **Syncthing** ([https://syncthing.net/](https://syncthing.net/)) runs continuously in the background to keep folders synced across Windows, macOS, and Linux. Mobile support relies on third-party apps - the official Syncthing Android app was discontinued in late 2024 (Android users now use community forks such as **Syncthing-Fork**), and iOS/iPadOS uses **Möbius Sync** (because iOS restricts continuous background syncing, mobile users should open the app and confirm sync has finished before switching devices).
* **FreeFileSync** ([https://freefilesync.org/](https://freefilesync.org/)) is a manual or scheduled folder-comparison and sync tool (useful for syncing between computers or to/from external drives and network shares). It runs on Windows, macOS, and Linux.

## App-based sync

Some applications have their own built-in cloud sync for projects across devices.

Clip Studio Paint has this feature and many people use it (note that the free storage tier is limited and larger libraries require a paid plan), though I prefer syncing methods that are not tied to a specific app.
