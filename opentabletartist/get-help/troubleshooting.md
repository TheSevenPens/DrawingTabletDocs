# Troubleshooting

## "Not connected to daemon" on the Health page

1. Click **Fix** on the "Not connected to daemon" card — it starts the daemon that comes with OTA and connects, morphing into a "Connecting to daemon…" state while it works.
2. If that doesn't resolve it, click **Open daemon page** (Advanced → Daemon) for the full controls. Choose **Start the daemon** if it isn't running. If it is running, choose **...** at the top right, then **Reconnect**.
3. The daemon auto-starts on app launch — if it didn't, check whether another OTD instance is already running.

If the daemon page reports that **OpenTabletDriver.Daemon.exe wasn't found**, the daemon exe is missing from your install. The app checks for it before every connection attempt and says so plainly instead of silently timing out. Re-extract the release zip completely — the **`Daemon/`** subfolder must sit next to `OpenTabletArtist.exe`.

## "OpenTabletDriver ... is running, but this version of OpenTabletArtist needs ..."

OTA works with the OpenTabletDriver release it ships with, and it won't connect to a daemon from a different release. The message names the version that is running and the one OTA needs. A daemon is usually already running because OpenTabletDriver was started separately.

Stop that daemon, then start the one that comes with OTA. OTA never stops another program without asking first. See the [Daemon tab](../use-ota/advanced/daemon-tab.md).

## "OpenTabletDriver needs the .NET 10 runtime"

OTA and the OpenTabletDriver daemon that comes with it both need the **.NET 10 runtime**, and neither includes it. Earlier versions of OTA needed .NET 8, or none at all; having .NET 8 installed is not enough now.

**If OTA won't open** and Windows says "You must install .NET to run this application", the runtime is missing. [Open Microsoft's download page for the .NET 10 runtime](https://aka.ms/dotnet-core-applaunch?missing_runtime=true&arch=x64&rid=win-x64&os=win10&apphost_version=10.0.0), run the x64 installer, then start OTA again.

**If OTA opens but can't connect**, the daemon quits as soon as it starts without .NET 10:

1. Open **Advanced → Daemon**.
2. Choose **Get .NET 10 from Microsoft**. It opens Microsoft's download page for your PC in your browser.
3. Run the installer, then come back to OTA and choose **Check again**.

## "No Tablet Detected" even though my tablet is plugged in

1. Make sure the daemon is running (Advanced → Daemon).
2. Wait a few seconds — the app reconciles with the daemon every 30 seconds (and immediately on connect).
3. If it still doesn't appear, unplug the tablet and plug it in again.

## A button's keyboard shortcut works everywhere except one app

Keyboard shortcuts are sent to Windows as ordinary key presses, and Windows does not let a normal program send keys to an app that is running **as administrator**. The pen itself still draws in that app, because pen input takes a different route, so only the shortcuts are affected.

If a shortcut works in your other apps but not in one, check whether that app is running as administrator. Starting it normally should fix it. The other way round, running OpenTabletDriver at the same privilege, follows from the same Windows rule but hasn't been tested here.

## A key seems stuck after switching profile or unplugging the tablet

A keyboard shortcut on a pen button is held down for as long as the button is held. It is released when you let go of the button or take the pen away from the tablet. If the profile changes or the tablet is disconnected while a button is held, the release can be missed and the key stays down. Pressing that key once on your keyboard releases it.

## Diagnostic log (for bug reports)

OpenTabletArtist keeps a small diagnostics log of its own at:

`%LOCALAPPDATA%\OpenTabletArtist\logs\app.log` *(rolled to `app.log.1` once it gets large)*

It records the background problems the app would otherwise handle quietly — daemon connection failures and retries, settings / preset / tablet-config read or save problems, plugin-repository lookups, and per-app profile switches that didn't apply. It only writes when something actually goes wrong, so a healthy run leaves little or nothing. If something isn't behaving and the reason isn't obvious, this file is the first place to look and the most useful thing to attach to a bug report.

*(This is separate from **Advanced → Console**, which streams the OpenTabletDriver **daemon's** log live.)*

## "Your settings couldn't be read" on the Health page

If your `settings.json` ever becomes corrupt or unreadable, OpenTabletArtist starts with defaults rather than crashing, and moves the unreadable file aside to a timestamped backup (`settings.json.corrupt-…`) next to it so nothing is lost. The Health page shows a "Your settings couldn't be read" card naming the backup. To recover, close the app and restore that backup file over `settings.json` in `%LOCALAPPDATA%\OpenTabletArtist\`. If the card instead says the file **couldn't be backed up**, copy `settings.json` somewhere safe before making changes — a later save may overwrite it.
