# DiUnpack RPM

IBM DiUnpack 3.04b: lists and extracts SAVEDSKF disk images without a diskette.
Copyright IBM, no license text. It does no CRC checking.

## Source

Put `Diunpack_3-04b.zip` (not in this repository) in `SOURCES/`, from
https://hobbesgram.org/download/os2/util-12/file-4/Diunpack_3-04b.zip
SHA-256 `42ede20083afc41ad40fdc3f409b72b4d61f91cf43e443fc3e89d7b363ffd927`

## Build

Run `build_rpm.cmd` on ArcaOS. The package is written to `RPMS/i686/`.

## Layout

`diunpack.exe` in `usr/bin`, documents in `usr/share/doc/diunpack`, and a DiUnpack
folder in Installed Software.

## Status

Built and tried on ArcaOS; works.
