# Advanced information

## Where your settings live

OpenTabletArtist (OTA) and OpenTabletDriver (OTD) are separate programs, and each keeps its own files. OTD's daemon does the actual tablet work, so **everything about how your tablet behaves belongs to OTD**: the area, the pen output, pressure, buttons, filters and calibration. OTA's own folder holds only how OTA itself looks and behaves.

Neither program keeps its settings in the Windows registry. The one registry value OTA writes is for **Start OpenTabletArtist when Windows starts**; see [Registry](advanced-information.md#registry).

The paths below are for Windows. To open one, paste it into the File Explorer address bar.

### OpenTabletDriver's folder

`%LOCALAPPDATA%\OpenTabletDriver`

| Inside it                    | What it is                                                                                                                                                                                                                |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `settings.json`              | All of your tablet settings, one profile per tablet, including the settings of every OTD plugin (OTA's plugin too; see [OTA's plugin](advanced-information.md#otas-plugin)). OTD writes it once a tablet has been set up. |
| `settings_bak-<number>.json` | A `settings.json` that OTD could not read. OTD moves the bad file aside under this name and starts again from its defaults.                                                                                               |
| `Presets\`                   | Your saved presets, one `.json` file each. OTA's **Settings → Presets** tab uses this same folder.                                                                                                                        |
| `Plugins\`                   | Installed OTD plugins, one folder each.                                                                                                                                                                                   |
| `Configurations\`            | Tablet configurations you added, such as the ones OTA's **Configs** tab downloads. OTD's built-in configurations are not here; they are part of the daemon itself.                                                        |
| `Logs\`                      | The daemon's log, as `*.log.json` files. OTD keeps the 20 most recent.                                                                                                                                                    |
| `Cache\`                     | Plugin listings OTD has downloaded. Safe to delete.                                                                                                                                                                       |
| `Temp\`, `Trash\`            | Used while installing and removing plugins. OTD deletes both each time it loads your settings.                                                                                                                            |
| `Recording\`                 | Raw tablet data from OTD's own tablet debugger, if you used its recording option. OTA does not write here.                                                                                                                |
| `Backup\`                    | Used only by OTD's own updater, which OTA does not use. Usually absent.                                                                                                                                                   |

**Portable copies of OTD.** If a folder named `userdata` sits next to the daemon program, OTD uses it instead of `%LOCALAPPDATA%\OpenTabletDriver`. The daemon that comes with OTA (in OTA's `Daemon\` folder) has no `userdata` folder, so it uses `%LOCALAPPDATA%\OpenTabletDriver`. A portable copy of OTD that you set up yourself may have one, which is why its settings can differ from what OTA shows.

OTD reads `%LOCALAPPDATA%` from its environment when it starts, and its daemon also accepts `--appdata <folder>` and `--config <folder>` on its command line. OTA starts the daemon with neither.

### OpenTabletArtist's folder

`%LOCALAPPDATA%\OpenTabletArtist`

| Inside it                           | What it is                                                                                                                                                              |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `settings.json`                     | OTA's preferences: theme, colors and background, hotkeys, which tablets OTA has already set up, which tablets you chose to keep off Windows Ink, and developer options. |
| `settings.json.corrupt-<date-time>` | An OTA `settings.json` that OTA could not read, moved aside so you can recover it. The **Health** page tells you when this happens.                                     |
| `logs\app.log`                      | OTA's own log. At about 1 MB it is renamed `app.log.1` and a new one starts.                                                                                            |

OTA's `settings.json` holds **no tablet settings**. Pressure, calibration and the pen output live in OTD's `settings.json`, so they keep working whether or not OTA is running.

**When you turn off Windows Ink for a tablet.** Choosing a pen output other than Windows Ink changes that tablet's output, which OTD saves in its `settings.json`. OTA also notes the tablet's name in its own `settings.json` so it does not switch that tablet back to Windows Ink by itself. Nothing system-wide changes: OTA does not touch the pen and Windows Ink settings that Windows itself keeps.

OTA always uses your own `%LOCALAPPDATA%` folder, even if the `LOCALAPPDATA` variable has been changed. To move OTA's folder (for testing), set `OTA_APPDATA` to another folder before starting OTA; OTA then uses `OpenTabletArtist` inside it. This does not move OTD's folder.

### Other places OTA writes

| Location                                    | When                                                                            |
| ------------------------------------------- | ------------------------------------------------------------------------------- |
| `%LOCALAPPDATA%\TabletDriverCleanup`        | Only if you installed the TabletDriverCleanup tool from **Settings → Drivers**. |
| `Documents\OpenTabletArtist\Recordings`     | Pen recordings you saved.                                                       |
| `Pictures\OpenTabletArtist`                 | Page screenshots, a developer option.                                           |
| Start menu, `Programs\OpenTabletArtist.lnk` | Only if you created the Start menu shortcut.                                    |
| `%TEMP%`                                    | Short-lived folders while installing or removing VMulti or the cleanup tool.    |

Installing the VMulti driver from **Settings → Drivers** adds a device and a driver package to Windows. They are not files in either folder; remove them with the VMulti card's **Uninstall**.

### Registry

* **OTA writes one value**, only while **Start OpenTabletArtist when Windows starts** is on (**Settings → System**): `OpenTabletArtist` under `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run`. Turning the option off deletes it.
* **OTA reads, but never writes**, a few keys under `HKEY_LOCAL_MACHINE` to check your Windows version and whether VMulti and its driver package are installed, for the **Health** page.
* **OTD uses no registry keys at all.**

### OTA's plugin

OTA has one OTD plugin of its own, **OpenTabletArtist Dynamics**. Each time OTA connects to the daemon, it copies the plugin into `%LOCALAPPDATA%\OpenTabletDriver\Plugins\OpenTabletArtistDynamics` if it is missing or older than OTA's copy. The plugin adds three filters to the daemon:

| Filter                          | What it does                                                                                                                                  |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenTabletArtist - Pen Dynamics | The pressure settings on the [Pressure tab](../use-ota/pen/pressure-tab.md): the curve's softness, the input and output range, and smoothing. |
| OpenTabletArtist - Calibration  | The correction measured on the [Calibration tab](../use-ota/tablet/calibration-tab.md).                                                       |
| OpenTabletArtist - Hover Limit  | A hover-distance limit. It is switched off in this version and has no effect.                                                                 |

**The plugin keeps no files of its own.** Like any OTD filter, each filter's settings are saved in that tablet's profile in OTD's `settings.json`. Your pressure curve and calibration therefore travel with OTD's settings and are included in presets.

OTA also installs the **Windows Ink** and **Windows Pen Pointer** plugins when you choose those pen outputs. Those are OpenTabletDriver community plugins, not OTA's. They go in `Plugins\Windows Ink` and `Plugins\Windows Pen Pointer`, and the output you choose is saved in OTD's `settings.json`.

### Back up or reset

**To back up**, quit OTA from the tray so the daemon stops, then copy both folders:

* `%LOCALAPPDATA%\OpenTabletDriver` holds everything about your tablets. `settings.json` and `Presets\` are what matter; `Plugins\` saves reinstalling plugins.
* `%LOCALAPPDATA%\OpenTabletArtist` holds OTA's look and hotkeys.

**To reset**, quit OTA from the tray, then rename the folder you want to reset (for example, to `OpenTabletDriver.old`) instead of deleting it, so you can go back. Then start OTA again.

* A fresh OpenTabletDriver folder starts your tablets from OTD's defaults, with no plugins. OTA puts its own plugin back when it connects; choose your pen output again to reinstall its plugin.
* A fresh OpenTabletArtist folder returns OTA to its default look and clears its hotkeys. Your tablet settings are not affected.

### macOS and Linux (experimental)

OTA on macOS and Linux is experimental. There, OTD's folder is `~/Library/Application Support/OpenTabletDriver` on macOS and `~/.config/OpenTabletDriver` (or `$XDG_CONFIG_HOME/OpenTabletDriver`) on Linux. OTA's own folder is `OpenTabletArtist` inside the system's local application-data folder.
