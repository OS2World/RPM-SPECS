# Theseus RPM

IBM's Theseus4 4.001 memory analyzer for OS/2.

## Source

Put `Theseus_4-001.exe` (a self-extracting zip, not in this repository) in
`SOURCES/`:

https://hobbesgram.org/download/os2/util-12/memory/Theseus_4-001.exe

SHA-256 `fc56ecaef3f23c41ea6190ec5e0781a02dc1bf3bea250d9302fce8eb72d4c85e`

## Build

Run `build_rpm.cmd` on ArcaOS. The package is written to `RPMS/i686/`.

## What it installs

- `usr\lib\theseus`: programs, manual, help, REXX scripts, header and library.
- `usr\lib\theseus0.dll`, `theseus1.dll`.
- A "Theseus" folder in Installed Software and a desktop icon.

## Note

Theseus is Copyright IBM. The download carries no licence that grants
redistribution, so check that before publishing the built package.
