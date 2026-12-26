# Qt6 RPM packaging for OS/2 / ArcaOS

Repackages Paul Smedley's binary release into RPMs, split by Qt component like
the Qt5 RPMs. Nothing is compiled.

Release 0.6 (2026-12-26). Packages:
https://github.com/OS2World/RPM-SPECS/releases/tag/qt6-6.12.1-0.6.20261227

Installed on the ArcaOS 5.1.1 Dev VM (2026-12-26); Dooble 2026.12.25 runs on it.

## Sources

Both are saved in `download\`.

| File | Bytes | SHA-256 |
|---|---|---|
| https://smedley.id.au/tmp/qt6-6.12.1-webengine-6.140.1-os2-20261217.zip (full release) | 390,221,584 | `252e3a34256db7f6dc2cc1ce36846176a271852b2d224a0772c1768927c92632` |
| https://smedley.id.au/tmp/qt6weben-6.140.1-20261227-qt-6.12.1.zip (new WebEngine DLL only) | 132,848,371 | `29d325cb469ae8ddb68acb2eeac24daeeda1c1e2b5d8131d423dfc30181c3bf2` |

The second zip replaces `lib\Qt6WebEn.dll` at build time.

## Layout

| Path | What |
|---|---|
| `tools\gen_spec.py` | generates the spec and file lists from the zip |
| `SPECS\qt6.spec`, `SPECS\files\` | generated, do not edit |
| `build_rpm.cmd` | runs `rpmbuild` on ArcaOS, writes `build.log` |
| `download\` | the upstream zip |
| `RPMS\pentium4\` | the built packages |

## Build

On Windows (or anywhere with Python 3):

    python tools\gen_spec.py download\qt6-6.12.1-webengine-6.140.1-os2-20261217.zip .

On ArcaOS (needs `rpm-build`):

    D:\Projects\RPM\Qt6\build_rpm.cmd

For a new release, change `VERSION`, `ZIPDATE`, `BASEDATE` and the `PATCH_*` values in
`gen_spec.py`.

## Packages

- Runtime: `qt6-qtbase`, `-qtbase-gui`, `-qtdeclarative`, `-qtsvg`,
  `-qtmultimedia`, `-qtwebengine`, `-qttools`, `-qtpositioning`, `-qtcharts`,
  `-qt5compat`, `-qtnetworkauth`, `-qtshadertools`, `-qtwebchannel`,
  `-qtwebsockets`, `-qttranslations`
- A `-devel` package for each component with development files
- `qt6-examples`
- `qt6` and `qt6-devel`: no files, they pull in the rest

The tree is installed as shipped under `/@unixroot/usr/lib/qt6`, so Qt should
find its plugins and QML modules relative to its own DLLs. `qt6-qtbase` therefore adds `...\usr\lib\qt6\lib` to `LIBPATH` when installed,
right after `usr\lib`, so ANPM's expected `.;\usr\local\lib;\usr\lib;` stays
first (release 0.5; built, script tested on a copy of `CONFIG.SYS`)
(with the netlabs `cube` tool; first backup in `CONFIG.QT6` on the boot drive)
and removes it on uninstall. Reboot after installing.

## Build quirks on this system (worked around)

| Symptom | Fix |
|---|---|
| `sh: Can't open .../rpm-tmp.*` in `%prep` | `set TZ=UTC0` (only happened with a `%changelog` and the default TZ) |
| `rpmbuild` not found, or no temp access over ssh | set `UNIXROOT` and `PATH` |
| missing `fontconfig.prov`, `script.req` | `AutoReqProv: no` in every package |
| missing `check-files` | `__check_files` set to nil; `rpmbuild` therefore does not report unpackaged files |

## To test

1. Install, add `LIBPATH`, reboot.
2. Start a widgets example and a QML example.
3. **QML plugin names.** 50 DLLs under `qml\` have the same file and module name
   as a library DLL in `lib\` (e.g. `qtquick2.dll`), and the plugin imports that
   name. Check that QML imports load.
4. WebEngine: a `webenginewidgets` example renders a page.

## Before publishing the packages

- The zip holds no licence texts, only SPDX files in `sbom\`. Add the LGPL/GPL
  texts and the Chromium notices, and point to the matching sources.
- Tell Paul Smedley, and confirm the package names with the ArcaOS/netlabs RPM
  maintainers so they do not clash.
- The OS2World forum thread was not read (bot protection), so any install notes
  there are not reflected here.
