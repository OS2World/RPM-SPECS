# FT RPM

FT 1.0 (File Type Modifier), a REXX script by Lachlan O'Dea that edits the .TYPE
extended attribute of files. Freeware: "You can copy FT as much as you want."

## Source

Put `FT_1-0.zip` (not in this repository) in `SOURCES/`, from
https://hobbesgram.org/download/os2/util-12/wps-2/FT_1-0.zip
SHA-256 `c86ddfb4ab8df0d251473fe2ac4770aafb7928ce7c44044767fea39a8ab140bf`

## Build

Run `build_rpm.cmd` on ArcaOS. The package is written to `RPMS/noarch/`.

## Layout

`ft.cmd` in `usr/bin`, documents in `usr/share/doc/ft`, and an "FT File Type
Modifier" folder in Installed Software.

## Status

Built and tried on ArcaOS; works.
