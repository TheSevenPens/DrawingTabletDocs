# Install on Linux

<mark style="color:$danger;">THESE ARE JUST SOME ROUGH NOTES - needs a lot of revision.</mark>

Things to know about OTD on Linux:

* OTD blacklists built-in Linux kernel modules (built-in drivers like `wacom`, `hid_uclogic`, and `hid_digimend_uclogic` depending on the package) and installs **udev rules** (system permission rules that let OTD talk directly to the USB device). Because this disables those kernel modules system-wide, **built-in support stops working for every tablet using those modules** while OTD is installed. See [Required Permissions](https://opentabletdriver.net/Wiki/Documentation/RequiredPermissions).
* OTD runs as a background **user service** (assuming a systemd-based install). To start it automatically: `systemctl --user enable opentabletdriver.service --now`.
* To get pen pressure, switch the output mode to **Artist Mode**.
* **With multiple monitors (especially a pen display):** Do not set _both_ OTD and your desktop settings to all screens, or your pen may span across the entire desktop. Pick one of the two approaches from the OTD FAQ:
  * Set OTD's display area to **Virtual Display** and select just the pen display in your desktop's tablet settings; **or**
  * Map the virtual tablet to **all screens** in your desktop's tablet settings and select just the pen display inside OTD.
* On **Wayland**, check the [OpenTabletDriver Linux FAQ](https://opentabletdriver.net/Wiki/FAQ/Linux) if multi-monitor mapping behaves unexpectedly.
