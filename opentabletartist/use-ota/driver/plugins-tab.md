# Plugins tab

<figure><img src="../../.gitbook/assets/image (21).png" alt=""><figcaption><p>driver page > plugins tab</p></figcaption></figure>

This is the list of OpenTabletDriver plugins that are installed. The **…** menu at the top can rescan the plugin folder or open it.

**Windows Ink** and **Windows Pen Pointer** are the two ways of sending the pen to Windows. Each says whether it is ready or what is missing, and which of your connected tablets use it. Windows Ink also says whether the VMulti driver it needs is installed; choose that to open the [VMulti tab](vmulti-tab.md).

Use a plugin's **…** menu to install or uninstall it. OTA comes with the version of each plugin it was tested with, and installs that one. It never downloads a plugin.

If a different version is installed, the card says which version OTA was tested with. If the installed plugin was built for another version of OpenTabletDriver, the card warns that it may be incompatible. Either way, the menu then offers **Restore the tested version**, which puts back the one that came with OTA.

Plugins are set up once for this PC. To change which of the two a tablet uses, go to its [Basics tab](../tablet/basics-tab.md).

**OpenTabletArtistDynamics** is OTA's own plugin. It does the pressure curve, pressure smoothing, anti-jitter and the calibration.
