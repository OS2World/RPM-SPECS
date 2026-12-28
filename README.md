# RPM-SPECS

RPM packaging for OS/2 and ArcaOS programs, by OS2World.

This repository holds the spec files and build scripts. It does not hold the
built packages or the upstream binaries they repackage.

| Folder | Package | What |
|---|---|---|
| [`Qt6`](Qt6/) | `qt6-*` | Paul Smedley's Qt 6.12.1 port, split by component |
| [`Dooble`](Dooble/) | `dooble` | Dooble web browser, on the Qt6 packages |
| [`AOO`](AOO/) | `openoffice` | Apache OpenOffice 4.1.16, IME test build |
| [`Theseus`](Theseus/) | `theseus` | IBM Theseus4 memory analyzer |
| [`VLC`](VLC/) | `vlc` | VLC media player 3.0.23, Qt 5 interface |
| [`DiUnpack`](DiUnpack/) | `diunpack` | IBM disk image unpacker |
| [`FT`](FT/) | `ft` | File Type Modifier REXX script |
| [`AssoEdit`](AssoEdit/) | `AssoEdit` | Workplace Shell association editor |
| [`SDL3`](SDL3/) | `SDL3`, `SDL3-devel`, `SDL3_image`, `_ttf`, `_mixer`, `_net` | SDL 3.4.22 alpha and satellite libraries |

Each folder has its own README with the source of the upstream files and how
to build.

The build scripts expect the repository at `D:\Projects\RPM`; change `TOP` in
`build_rpm.cmd` otherwise.

## Licence

The packaging scripts are under the BSD 3-Clause licence, see [`LICENSE`](LICENSE).

It does not cover the packaged programs. `Dooble/SOURCES/LICENSE`, `dooble.png`
and the icons made from it come from the Dooble project
(https://github.com/textbrowser/dooble). Qt has its own licences.
