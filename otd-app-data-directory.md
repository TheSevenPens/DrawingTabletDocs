# OpenTabletDriver application data directory

If you are doing more advanced things with OTD, you should be familiar with this folder.

No matter where OpenTabletDriver is installed, when it is running, it will put its data into a user-specific application data folder. It holds your settings, presets, plugins, and logs.

## Windows

The location of the folder is here: `%localappdata%\OpenTabletDriver`

This expands to a path that should look like:

`C:\Users\username\AppData\Local\OpenTabletDriver`

This is what the folder looks like:

<figure><img src=".gitbook/assets/otd-app-data-directory-1.png" alt=""><figcaption></figcaption></figure>

### Pro tip: Quickly get to the AppData folder on Windows

Press `Windows+R`, then type `appdata`.

It will open a window directly to that folder.

![](.gitbook/assets/otd-app-data-directory-2.png)

## macOS

The location of the folder is here: `~/Library/Application Support/OpenTabletDriver`

This expands to a path that should look like:

`/Users/username/Library/Application Support/OpenTabletDriver`

OTD also keeps a cache folder at `~/Library/Caches/OpenTabletDriver`.

### Pro tip: Quickly get to the folder on macOS

macOS hides the `Library` folder, so you will not see it by browsing in Finder.

* In Finder, press **Shift+Command+G**, or click **Go** > **Go to Folder**.
* Type `~/Library/Application Support/OpenTabletDriver`, then press **Return**.

## Related topics

* [Uninstall OpenTabletDriver on Windows](otd-windows-uninstall.md)
* [Uninstall OpenTabletDriver on macOS](otd-macos-uninstall.md)
