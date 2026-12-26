Dooble 2026.12.25 for OS/2 and ArcaOS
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
- In the 2026.10.17 build, YouTube video did not play and some buttons had
  no icon. This build has not been checked for that.

Packaging
---------
RPM package by OS2World. The program was built against Qt 6.12.
Licence: BSD 3-clause style, see the LICENSE shortcut.
