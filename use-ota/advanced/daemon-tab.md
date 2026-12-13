# Daemon tab

<figure><img src="../../.gitbook/assets/image (18).png" alt=""><figcaption><p>advanced page > daemon tab</p></figcaption></figure>

The daemon is the OpenTabletDriver program that actually drives your tablet. This tab shows its state and lets you start, stop or restart it.

* **Status** and **Connection**: whether OTA is connected to it, and since when.
* **Daemon**: which daemon this is. **Bundled with OpenTabletArtist** is the one that comes with OTA.
* **Version** and **This app**: the daemon's OpenTabletDriver version, and the version this OTA ships with.
* **Location**: where the daemon's program is.

OTA works with the OpenTabletDriver release it ships with. If a daemon from a different release is already running, for example one started by a separate OpenTabletDriver install, OTA doesn't connect to it. It says which version is running and which one it needs, and the fix is to stop that daemon and start the one that comes with OTA. OTA never stops another program without asking first. If only the last number differs, such as 0.6.8.1 against 0.6.8.0, OTA connects and adds a note. The note is stronger when the daemon is the older one, because it may be missing fixes.
