VLC media player 3.0.23 (Qt 5) for OS/2 and ArcaOS - RPM package by OS2World
===========================================================================

OS/2 port by KO Myung-Hun: https://github.com/komh/vlc-os2

The file "readme.eng" is the port's own one. Its installation steps are not
needed with this package: the DLLs are in %UNIXROOT%\usr\lib, so CONFIG.SYS
does not change and no reboot is needed.

The Qt 5 interface is experimental; the port's author reports GUI bugs.

To write a log for a problem report:
  vlc -vvv --file-logging mediafile > vlc-err.txt 2>&1

Source code: VLC 3.0.23 from https://www.videolan.org/vlc/ plus the OS/2
changes in src.zip, next to this file.
