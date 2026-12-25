# AssoEdit RPM

AssoEdit 2.1.2, the Workplace Shell association editor by Henk Kelder, updated by
Andy Willis and Lewis Rosenthal. Free to use and distribute, at your own risk.

This is release 2. It upgrades the earlier `AssoEdit-2.1.2-1` package and adds a
folder under Installed Software.

## Source

Put `AssociationEditor_2-1-2.zip` (not in this repository) in `SOURCES/`, from
https://hobbesgram.org/download/os2/util-12/wps-2/AssociationEditor_2-1-2.zip
SHA-256 `9054f3d757caf303f572b005ad5a7470b6cfb78f52a73d9048716554ced69e02`

## Build

Run `build_rpm.cmd` on ArcaOS. The package is written to `RPMS/pentium4/`, the
same architecture as release 1.

## Layout

`ASSOEDIT.exe` and its icon in `usr/bin`, the help file in `usr/share/os2/help`,
documents in `usr/share/doc/AssoEdit-2.1.2`, an AssoEdit folder in Installed
Software and a desktop shadow.

`WPTOOLS.DLL` is needed and not packaged: ArcaOS already has it.

## Status

On ArcaOS: upgrade from release 1, removal and new install work; the program and
its help open.
