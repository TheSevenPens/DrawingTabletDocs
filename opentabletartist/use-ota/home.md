# Home page

Home shows your tablets on the left, and what OTA is on the right.

* **Your tablets**: every tablet OTA knows about, in one list. The ones plugged in now come first, then the ones OTA remembers, each with when it was last seen. Double-click a tablet to open its settings. The **…** menu on a tablet does the same, and can forget a tablet you no longer use.
* **About OTA**: the OTA version, and links to help, the supported tablets list, the source code, the releases and the user manual.

Your presets have a [page of their own](presets.md).

Anything that needs attention is on the [Health page](health.md), and a number on its tab says how many findings there are.

<figure><img src="../.gitbook/assets/image (2).png" alt=""><figcaption><p>home page</p></figcaption></figure>

## Finding your way around

**home**, **tablet**, **pen**, **scribble** and **presets** are across the top. **driver**, **app** and **health** are above them, in the corner of the window.

Each page applies to one thing, and **APPLIES TO** at the right says what it is:

| Page | Applies to |
| --- | --- |
| [Tablet](tablet/README.md), [Pen](pen/README.md), [Scribble](scribble.md) | The tablet you pick. Choose the name to switch to another tablet. |
| [Presets](presets.md) | All your tablets |
| [Driver](driver/README.md) | This PC |
| [App](app/README.md) | OTA itself |

## The bar at the bottom

The bar along the bottom of the window is on every page:

* **daemon**, at the left, has a colored dot and says whether OTA is connected to the OpenTabletDriver daemon. Click it to open the [Daemon tab](driver/daemon-tab.md).
* **Save** (the disk icon) writes the settings you are using now, for all your tablets, to OpenTabletDriver's settings file. Changes work as soon as you make them, but they are lost when the daemon restarts unless you save them. You can also press **Ctrl+S**.
* **Revert to saved** (the icon beside it) undoes every change since you last saved.
* On a page with no tablet settings, such as Driver, the bar says **Nothing to save on this page** in place of those two. If you have changes from another page, it says **Unsaved tablet changes** and keeps them.
* **OTD** opens OpenTabletDriver's own window. It edits the same settings, so if you change something there, OTA pauses until you choose **Reload settings**.
