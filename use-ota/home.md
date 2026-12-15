# Home page

Home shows your tablets on the left and your presets on the right.

* **Your tablets**: every tablet OTA knows about, in one list. The ones plugged in now come first, then the ones OTA remembers, each with when it was last seen. Double-click a tablet to open its settings. The **…** menu on a tablet does the same, and can forget a tablet you no longer use.
* **About OTA**: the OTA version, and links to help, the supported tablets list, the source code, the releases and the user manual.
* **presets**: your saved presets. Click one to load it. If you have unsaved changes OTA asks about them first. **Details** opens the [Presets tab](settings/presets-tab.md).

Anything that needs attention is on the [Health page](health.md), and a number on its tab says how many findings there are.

<figure><img src="../.gitbook/assets/image (2).png" alt=""><figcaption><p>home page</p></figcaption></figure>

## The bar at the bottom

The bar along the bottom of the window is the same on every page:

* **daemon**, at the left, has a colored dot and says whether OTA is connected to the OpenTabletDriver daemon. Click it to open the [Daemon tab](advanced/daemon-tab.md).
* **Save** (the disk icon) writes the settings you are using now to OpenTabletDriver's settings file. Changes work as soon as you make them, but they are lost when the daemon restarts unless you save them. You can also press **Ctrl+S**.
* **Revert to saved** (the icon beside it) undoes every change since you last saved.
* **OTD** opens OpenTabletDriver's own window. It edits the same settings, so if you change something there, OTA pauses until you choose **Reload settings**.
