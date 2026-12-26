# Dooble RPM for OS/2 / ArcaOS

Packages a prebuilt `Dooble.exe` on top of the Qt6 RPMs in `..\Qt6`.

Status (2026-12-26): **2026.12.25-1.** Installed over dooble 2022.10.15 on the
ArcaOS 5.1.1 Dev VM with Qt6 release 0.6; it starts, renders a local page and runs
JavaScript. Web sites and YouTube not checked. Download:
https://github.com/OS2World/RPM-SPECS/releases/tag/dooble-2026.12.25-1

Upgrading from 2026.10.17 release 1 would delete the program (case-only rename on a
case-insensitive file system): `rpm -e dooble` first.

## Source

- Forum attachment: https://forum.os2world.com/index.php?action=dlattach;attach=23723
- `SOURCES\dooble-2026-12-25-Qt6_12.zip` (2,976,967 bytes), SHA-256
  `f8f379cd9d88f2fee1657f10c47121f704037896f5b6349bcc9aa7d5c356074f`
- Holds `dooble.exe` (2026.12.25, built against Qt 6.12), an icon and a PNG
- `SOURCES\LICENSE`: copied from https://github.com/textbrowser/dooble

## Build

    D:\Projects\RPM\Dooble\build_rpm.cmd

Output: `RPMS\pentium4\dooble-2026.12.25-1.oc00.pentium4.rpm`

The build takes `Dooble.exe` from the zip above, which is not in
the git repository: download it from the forum link above into `SOURCES\`.

When testing over ssh, set `COMSPEC`: without it `wps-object` fails to save its
list and removes the last object it created.

## What it installs

- `/@unixroot/usr/bin/dooble.exe`
- A Dooble icon on the desktop
- Programs > Installed Software > Dooble: the program, README and LICENSE
- `/@unixroot/usr/share/doc/dooble/README-os2.txt`
- From release 5: a CHANGES shortcut and three web page objects in the folder
- From release 5 the program icon is made from `SOURCES\dooble.png`
  (`python tools\png2ico.py SOURCES\dooble.png SOURCES\dooble.ico SOURCES\dooble.res`) and bound
  into the exe with `rc.exe` during the build

## To test

- Start it with the Qt6 `lib` directory on `LIBPATH`.
- Load a web page, which needs `QtWebEngineProcess.exe` and the WebEngine
  resources to be found under `/@unixroot/usr/lib/qt6`.

## Before publishing the packages

- Ask who built this `dooble.exe` and from which source, and credit them.
