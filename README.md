# RPM-SPECS

RPM packaging for OS/2 and ArcaOS programs, by OS2World.

This repository holds the spec files and build scripts. It does not hold the
built packages or the upstream binaries they repackage.

| Folder | Package | What |
|---|---|---|
| [`Qt6`](Qt6/) | `qt6-*` | Paul Smedley's Qt 6.12.1 port, split by component |
| [`Dooble`](Dooble/) | `dooble` | Dooble web browser, on the Qt6 packages |

Each folder has its own README with the source of the upstream files and how
to build.

The build scripts expect the repository at `D:\Projects\RPM`; change `TOP` in
`build_rpm.cmd` otherwise.

`Dooble/SOURCES/LICENSE` and `dooble.png` come from the Dooble project
(https://github.com/textbrowser/dooble). No licence has been chosen yet for the
packaging scripts.
