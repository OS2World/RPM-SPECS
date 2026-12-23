Theseus4 4.001 for OS/2 and ArcaOS - RPM package by OS2World
============================================================

Theseus4 is IBM's memory analyzer for OS/2. It needs no device driver.
(C) Copyright IBM Corporation. IBM provides it "AS IS", without warranty.

Installed files
  %UNIXROOT%\usr\lib\theseus          programs, manual, help, sample REXX
                                      scripts, THESEUS0.H and THESEUS0.LIB
  %UNIXROOT%\usr\lib\theseus0.dll     function DLLs for C and REXX
  %UNIXROOT%\usr\lib\theseus1.dll

Command line tools and scripts
  Change to the program directory first:
    cd %UNIXROOT%\usr\lib\theseus
    getram
    getws
    leakdet

The file "readme" is IBM's original one. Its installation steps are not
needed with this package. If CONFIG.SYS still has a driver line from an old
Theseus version (THESEUS2.SYS or THESEUS5.SYS), remove it.
