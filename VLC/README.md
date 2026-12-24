# VLC RPM

VLC media player 3.0.23 with the Qt 5 interface: KO Myung-Hun's OS/2 port
(https://github.com/komh/vlc-os2).

## Source

Put these in `SOURCES/`:

- `vlc-3.0.23-qt5.zip` (not in this repository) from
  https://hobbesgram.org/download/os2/apps/mmedia-6/video-4/players-4/vlc-3.0.23-qt5.zip
  SHA-256 `60047dc6c0b56a2423f97c2327694283716f2a218afaa5c374126535a49e36f8`
- `COPYING` (GPL 2) and `COPYING.LIB` (LGPL 2.1), included here.

## Build

Run `build_rpm.cmd` on ArcaOS. The packages are written to `RPMS/i686/`:
`vlc` and `vlc-devel`.

## Layout

The port expects its files under `/@unixroot/vlc2`, with `vlc2\lib` added to
LIBPATH. The package uses the normal `usr` layout instead: VLC finds its
plugins and data relative to `vlccore.dll`, and `usr\lib` is already on
LIBPATH, so `CONFIG.SYS` is not changed.

## Status

On the ArcaOS 5.1.1 development VM: install and removal work, the Qt interface
opens, and the plugins and Lua scripts are found. Audio and video playback are
not verified; that VM's multimedia setup is incomplete (`MMOS2\DLL` is not on
LIBPATH).
