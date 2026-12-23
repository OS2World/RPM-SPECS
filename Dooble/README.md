# Dooble RPM for OS/2 / ArcaOS

Packages a prebuilt `Dooble.exe` on top of the Qt6 RPMs in `..\Qt6`.

Status (2026-12-23): **release 5 is built.** Release 1 was run on ArcaOS 5.1.2:
Dooble opens its window and loads web pages (OS2World, YouTube). YouTube video
playback fails ("Something went wrong") and some YouTube button icons are blank;
cause not investigated.

Upgrading from release 1 to a later one would delete the program (case-only rename on a
case-insensitive file system): `rpm -e dooble` first.

## Source

- Forum attachment: https://forum.os2world.com/index.php?action=dlattach;attach=23037
- `SOURCES\Dooble_qt6.8.zip` (1,925,820 bytes), SHA-256
  `0dfaf908a28c0a15a65f809be39d8f3bf0a6fa9fd2ca4b8bb08276dfff043fa4`
- Holds only `Dooble.exe`, version 2026.10.17
- `SOURCES\LICENSE`: copied from https://github.com/textbrowser/dooble

## Build

    D:\Projects\RPM\Dooble\build_rpm.cmd

Output: `RPMS\pentium4\dooble-2026.10.17-5.oc00.pentium4.rpm`

The build takes `Dooble.exe` from `SOURCES\Dooble_qt6.8.zip`, which is not in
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

## Qt version

The program was built against Qt 6.8.5 and imports Qt functions by name. All of
the roughly 2,000 it uses exist in the 6.12.1 DLLs. That shows it should load;
it does not show it behaves correctly.

## To test

- Start it with the Qt6 `lib` directory on `LIBPATH`.
- Load a web page, which needs `QtWebEngineProcess.exe` and the WebEngine
  resources to be found under `/@unixroot/usr/lib/qt6`.

## Before publishing the packages

- Ask who built this `Dooble.exe` and from which source, and credit them.
