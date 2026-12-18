# Windows on ARM

## Overview

Windows computers running on ARM processors (such as Qualcomm Snapdragon X series Copilot+ PCs) offer cooler-running, quieter machines with strong battery life.

**SUMMARY:** Windows on ARM has improved significantly since 2024–2025. All four major drawing tablet brands now offer Windows on ARM drivers, Microsoft's **Prism** x64 emulator gained AVX/AVX2 support in late 2025, and many mainstream and creative apps now run natively on ARM. Even so, you can still run into occasional compatibility or performance quirks with emulated apps, plugins, older tablets, or smaller hardware brands.

**MY RECOMMENDATION**

* **Default choice:** Standard x64 (Intel or AMD) Windows PCs are still the safer, lower-friction choice for digital art - especially if you use older tablets, smaller tablet brands, emulated drawing apps, or third-party plugins.
* **If you want Windows on ARM:** Drawing tablets can work well on Windows on ARM today, but before buying, verify that **your exact tablet model** has an ARM64 driver (not just the brand) and that your specific drawing apps and plugins work well on ARM.

## Why drivers matter more than apps

Windows on ARM can run most standard x64 **applications** through its built-in **Prism** emulator. However, Windows **cannot emulate x64 hardware drivers**. If a drawing tablet does not have an ARM64-compatible driver, the manufacturer's driver will not install or work - leaving you with only Windows' built-in PnP support (if the tablet supports it) or a third-party driver like OpenTabletDriver.

## Drawing tablet compatibility with Windows on ARM

As of 2026-12-16:

* **Wacom (ARM support available)**
  * ARM64 support is included in the unified Windows driver starting with version `6.4.9-2` (released 2025-02-12) and continues to be actively maintained in current releases (such as `6.4.15-1`).
  * I have tested this driver on a Windows 11 ARM PC and can confirm it works.
  * *Note:* Legacy Wacom tablets that are no longer supported by driver `6.4.9+` (such as older models stuck on `6.3.x`) do not receive ARM64 driver support from Wacom.
* **XP-Pen (ARM support available)**
  * ARM64 support is included in the Windows driver starting with version `4.0.6.241211` (released 2025-01-14).
  * I have tested this driver on a Windows 11 ARM PC and can confirm it works.
* **Xencelabs (ARM support available - separate download)**
  * Separate ARM64 driver available since version `1.3.4-75` (released 2024-09-27).
  * I have tested this driver on a Windows 11 ARM PC and can confirm it works.
  * *Note:* For Xencelabs, the ARM64 driver is still a separate download and has lagged behind the main x64 Windows driver (`1.3.5.x`) in updates and newer features.
* **Huion (ARM support available on V20 driver)**
  * Huion added Windows on ARM support to its **V20 driver** in mid-2026 (`v20.0.1.115` / `v20.0.1.118` and newer) for V20-compatible tablets.
  * *Note:* For older Huion tablets that are not supported by the V20 driver (such as models on V15/V14 drivers), Huion instructs ARM users to contact `service@huion.com` to request an ARM-compatible driver.
* **OpenTabletDriver (ARM build available)**
  * OpenTabletDriver now publishes an official Windows on ARM build (`win-arm64`), though setup details and plugin support on ARM64 can still differ from x64.
* **Smaller brands (GAOMON, VEIKK, Ugee, etc.)**
  * Drivers for smaller tablet brands are still largely x64-only. Check the manufacturer's download page before assuming ARM64 support.
* **Windows PnP (built-in support)**
  * Tablets that support [Windows PnP drivers](windows-pnp-support.md) also work out of the box on Windows on ARM without installing a manufacturer driver, with the same limitations as on x64 Windows (Windows Ink only, no button remapping, no Force Proportions, etc.).

## Creative apps on Windows on ARM

Even when your tablet driver works, check whether your drawing apps run natively or under Prism emulation:

* **Native ARM64:** Adobe Photoshop, Illustrator, InDesign, Lightroom, Premiere, After Effects, Audition, Media Encoder, and Substance Painter (beta); Affinity (native since v2.5); Blender.
  * *Note:* Some Adobe apps (such as Lightroom Classic and Acrobat) still run via emulation, and third-party Adobe plugins/extensions still have limitations on Windows on ARM.
* **Emulated (x64 via Prism):** Clip Studio Paint (works under emulation; 3D features require installing Microsoft's *OpenCL, OpenGL, and Vulkan Compatibility Pack* from the Microsoft Store) and Krita (official Windows release runs under Prism emulation).

## Older Windows ARM devices

Microsoft previously released versions of the Surface Pro using the SQ1 and SQ2 ARM processors. Interestingly, recent Windows improvements for ARM seem to be improving performance on these older devices.

See this Reddit thread: [**r/Surface - Windows 11 24H2 update made my ARM tablet faster!**](https://www.reddit.com/r/Surface/comments/1czcxoc/windows_11_24h2_update_made_my_arm_tablet_faster/) 2024-05-23

## Checking app compatibility

You will get the best performance and battery life from apps built natively for ARM64. You can check app compatibility using:

* [https://worksonwoa.com/](https://worksonwoa.com/) - searchable database of verified apps and games on Windows on ARM
* [https://armrepo.ver.lt/](https://armrepo.ver.lt/) - directory of apps with native ARM64 builds
