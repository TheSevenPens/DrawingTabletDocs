# Daemon tab

<figure><img src="../../.gitbook/assets/image (18).png" alt=""><figcaption><p>advanced page > daemon tab</p></figcaption></figure>

The daemon is the OpenTabletDriver program that actually drives your tablet. This tab shows its state and lets you start, stop or restart it.

## Its state

The heading tells you the daemon's state, and the sentence under it says what that means:

* **Connected**: the daemon is running and OTA is connected to it. The sentence also says whether it is the one that came with OTA or another copy.
* **Not connected**: a daemon is running, but OTA isn't connected to it.
* **Not running**: no daemon is running, so your tablet's settings have no effect. Choose **Start the daemon**.
* **Wrong version**: a daemon from a different OpenTabletDriver release is running. Choose **Stop this daemon**, then start the one that comes with OTA. See [Versions](#versions).

While the daemon is starting, stopping or connecting, the heading says so instead.

## Start, stop or restart it

Choose the **...** button at the top right for **Start**, **Restart** and **Stop**. Only the ones that apply are shown. The first item is **Refresh status** while OTA is connected, and **Reconnect** while it isn't.

## Details

Under the line are up to three columns:

* **the daemon**: its OpenTabletDriver version, how long it has been running, and since when OTA has been connected.
* **this app**: your OTA version, and the OpenTabletDriver version it comes with.
* **where it is**: where the daemon's program is. Choose **Open folder** to go there.

## Versions

OTA works with the OpenTabletDriver release it ships with. If a daemon from a different release is already running, for example one started by a separate OpenTabletDriver install, OTA doesn't connect to it. It says which version is running and which one it needs, and the fix is to stop that daemon and start the one that comes with OTA. OTA never stops another program without asking first. If only the last number differs, such as 0.6.8.1 against 0.6.8.0, OTA connects and adds a note. The note is stronger when the daemon is the older one, because it may be missing fixes.
