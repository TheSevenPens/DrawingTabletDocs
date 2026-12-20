# Transferring files between devices

## Overview

These days we may be doing our digital art on multiple devices. For example, we could be working most of the day on our desktop computer and then want to continue our work on a laptop or on a mobile device like an iPad or Samsung Galaxy Tab.

To make this work, we need to make sure our digital art files are available on these devices. There are different options, each with its own advantages and disadvantages.

This document covers several options that I am familiar with or have used.

## Cloud-based sync

This method involves a "cloud-based drive" - a folder that lives in the cloud and is synced across your devices.

Popular options include:

* Google Drive
* Microsoft OneDrive
* iCloud Drive (especially convenient between Mac and iPad)
* Dropbox

*Tip for large art files:* Let cloud sync finish completely before opening a large working file (`.clip`, `.psd`, `.kra`) on another device, and avoid editing the same file simultaneously on two devices - sync conflicts can create duplicate copies or occasionally corrupt large project files.

## Direct file transfer (local network)

If you're looking for an easy way to send files between devices on the same network without signing up for an account or cloud storage, there are a few great options.

My favorite cross-platform option is **LocalSend** ([https://localsend.org/](https://localsend.org/)):

* It is free and open-source.
* It is very popular.
* It works across many operating systems (Windows, macOS, Linux, Android, iOS/iPadOS).
* It's extremely fast.
* It's extremely simple.

If all of your devices are in the same ecosystem, built-in tools like **AirDrop** (macOS / iPadOS / iOS) or **Quick Share** (Android / Windows) are also very convenient.

## USB flash drive or external SSD

For very large multi-gigabyte files (like huge PSDs, animations, or 3D projects), a fast USB-C flash drive or external SSD is often the quickest zero-setup option. Formatting the drive as **exFAT** allows it to work across Windows, macOS, Linux, iPadOS, and Android.

## NAS-based shared folders

All NAS devices offer "shared folders" - folders that devices on your home or workplace network can access directly given the right permissions.

## NAS-based sync

Effectively this is like a "Google Drive," except your devices sync with your own NAS rather than a third-party cloud. This keeps your data in your hands.

Some NAS devices offer their own "drive" software. I use a Synology NAS with Synology Drive.

## Peer-to-peer and folder sync

Peer-to-peer sync works like other sync methods - except there isn't a central cloud server or NAS. Files are synced directly between participating devices.

* **Syncthing** ([https://syncthing.net/](https://syncthing.net/)) runs continuously in the background to keep folders synced across Windows, macOS, Linux, and Android (and iOS via third-party clients like Mobius Sync).
* **FreeFileSync** ([https://freefilesync.org/](https://freefilesync.org/)) is a manual or scheduled folder-comparison and sync tool (useful for syncing between computers or to/from external drives and network shares). It runs on Windows, macOS, and Linux.

## App-based sync

Some applications have their own built-in cloud sync for projects across devices.

Clip Studio Paint has this feature and many people use it, though I prefer syncing methods that are not tied to a specific app.
