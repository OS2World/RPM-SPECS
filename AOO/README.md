# OpenOffice RPM for OS/2 / ArcaOS

Packages the Apache OpenOffice 4.1.16 "IME test 2" build.

Status (2026-12-23): **builds on ArcaOS 5.1.1; reported working on ArcaOS
5.1.2.** The package holds all files of the source zip. Install it with `yum localinstall`,
which fetches dependencies such as `apr-util` and `serf` from netlabs.

## Source

- https://rpm.netlabs.org/test/AOO/AOO_OS2-4.1.16-IME-test2.7z
- 132,827,827 bytes, saved in `download\`
- SHA-256 `9e3877335e45f2a0adc0357e16ea4168301553b0439991a16073392c82815373`

## Build

On Windows 10 or later, repack the archive (ArcaOS has no 7-Zip by default):

    python tools\make_source.py

On ArcaOS (needs `rpm-build` and `unzip`):

    D:\Projects\RPM\AOO\build_rpm.cmd

## What it installs

- The program tree in `/@unixroot/usr/lib/openoffice`
- An OpenOffice icon on the desktop
- Programs > Installed Software > OpenOffice: OpenOffice, Writer, Calc,
  Impress, Draw, Base, Math, README OS2, README, LICENSE, CHANGES

## Notes

- `UCLIP.DLL` (imported by `program\sysdtran.dll`) is not provided by any RPM,
  so the package does not require or install it.
- The upstream file is in netlabs' `test` directory. Ask its builders before
  publishing the RPM.
