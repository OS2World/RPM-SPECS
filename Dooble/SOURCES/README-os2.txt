Dooble 2026.10.17 for OS/2 and ArcaOS
=====================================

Dooble is a web browser built on Qt WebEngine.
Home page: https://github.com/textbrowser/dooble

Requirements
------------
The Qt 6.12.1 packages (installed with this one by yum).

Add the Qt 6 library folder to the LIBPATH line in CONFIG.SYS and reboot:

    C:\usr\lib\qt6\lib;

(use your own drive letter if UNIXROOT is not C:). Without it Dooble fails
with SYS1804 ... QT6CORE.

Known issues
------------
- YouTube video does not play.
- Some buttons on YouTube have no icon.

Packaging
---------
RPM package by OS2World. The program was built against Qt 6.8.5.
Licence: BSD 3-clause style, see the LICENSE shortcut.
