# SDL 3 RPM packaging for OS/2 / ArcaOS

Repackages the binary release from https://github.com/OS2World/LIB-SDL3-os2
(`v3.4.22-a3`, alpha). Nothing is compiled. The split follows the netlabs SDL2
packages.

| Package | Version | Holds |
|---|---|---|
| `SDL3` / `SDL3-devel` | 3.4.22 | `sdl3.dll` / headers, import libraries, pkg-config, CMake files |
| `SDL3_image` / `-devel` | 3.4.10 | `sdl3img.dll` / development files |
| `SDL3_ttf` / `-devel` | 3.2.2 | `sdl3ttf.dll` / development files |
| `SDL3_mixer` / `-devel` | 3.2.6 | `sdl3mix.dll` / development files |
| `SDL3_net` / `-devel` | 3.2.0 | `sdl3net.dll` / development files |

## Source

Put `sdl3-os2-3.4.22-a3.zip` from the release into `SOURCES\` (not in git).
SHA-256 `a93f1b0fe2a318de8af723d42961402b63ad6708b8348aca6b55d4629f2906c9`

Releases 2 and 3 also need `SOURCES\sdl3-fixed.dll` (not in git): `sdl3.dll` built from
the a3 sources with `SOURCES\os2-sdl3-fixes.patch` applied
(release 3 also has the joystick fix). It fixes joysticks reading as held down when
`GAMEPAD.SYS` is loaded and no pad is connected, black windows
(created hidden, then shown) and unmasked FPU exceptions. Drop both once an SDL3
release contains the fixes.

## Build

    python tools\gen_spec.py          (writes SPECS\SDL3.spec)
    D:\Projects\RPM\SDL3\build_rpm.cmd   (on ArcaOS)

`SOURCES\SDL3Config.cmake` and `SDL3ConfigVersion.cmake` were written for these
packages; the release has no CMake files.

## Building programs

    gcc -Zhigh-mem -o app.exe app.c $(pkg-config --cflags --libs sdl3)

`-Zomf` builds (CMake uses them) need `EMXOMFLD_TYPE=WLINK`,
`EMXOMFLD_LINKER=wl.exe` and `EMXOMFLD_PRELINK=0` where `ilink` is absent.
