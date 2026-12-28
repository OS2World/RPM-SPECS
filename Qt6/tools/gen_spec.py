#!/usr/bin/env python3
"""Generate SPECS/qt6.spec and SPECS/files/*.list from an unpacked Qt6 release.

usage: gen_spec.py <release zip> <RPM/Qt6 dir>

Reads the zip directly, so no unpacked copy can go stale.

Packages follow the Qt source repositories, as the Qt5 RPMs do. A file's
repository comes from the release's sbom/*.spdx, else from its module name.
Dependencies between packages come from the DLL import tables.
"""
import collections
import os
import re
import struct
import sys
import zipfile

ZIP, OUT = zipfile.ZipFile(sys.argv[1]), sys.argv[2]
TOPDIR = "qt6-6.12.x/"
MEMBERS = {i.filename[len(TOPDIR):]: i for i in ZIP.infolist()
           if not i.is_dir() and i.filename.startswith(TOPDIR)}
assert len(MEMBERS) == sum(not i.is_dir() for i in ZIP.infolist()), "layout changed"
VERSION, ZIPDATE = "6.12.1", "20261228"
BASEDATE = "20261217"   # the last full release
# later rebuilds of single files, laid over the full release:
# zip name, member -> installed path (same imports as the file it replaces)
PATCH_ZIP = "qt6weben-6.140.1-20261228-qt-6.12.1.zip"
PATCH_MEMBER, PATCH_PATH = "qt6weben.dll", "lib/Qt6WebEn.dll"
assert PATCH_PATH in MEMBERS

# module-name fragment -> repository, first match wins
RULES = [
    ("webengine", "qtwebengine"), ("webchannel", "qtwebchannel"),
    ("websocket", "qtwebsockets"), ("chart", "qtcharts"),
    ("multimedia", "qtmultimedia"), ("spatialaudio", "qtmultimedia"),
    ("ffmpeg", "qtmultimedia"), ("resonanceaudio", "qtmultimedia"),
    ("positioning", "qtpositioning"), ("svg", "qtsvg"),
    ("networkauth", "qtnetworkauth"), ("shadertools", "qtshadertools"),
    ("core5", "qt5compat"), ("designer", "qttools"), ("uitools", "qttools"),
    ("uiplugin", "qttools"), ("help", "qttools"), ("linguist", "qttools"),
    ("qdoc", "qttools"), ("qttools", "qttools"), ("qml", "qtdeclarative"),
    ("quick", "qtdeclarative"), ("labs", "qtdeclarative"),
    ("packetprotocol", "qtdeclarative"),
]
# programs the SPDX files do not list
EXE_RULES = [
    (r"^(lcheck|lconvert|linguist|lrelease|ltext2id|lupdate|assistant|designer|"
     r"pixeltool|qdbus(viewer)?$|qdistance|qhelp|qtattrib|qtdiag|qtplugininfo)",
     "qttools"),
    (r"^(qml|svgtoqml)", "qtdeclarative"),
    (r"^qsb", "qtshadertools"),
    (r"^(webengine|qwebengine|qtwebengine)", "qtwebengine"),
]
# external DLL -> exact file name on disk, where it differs
DISK_NAME = {"ossl3": "Ossl3"}
# part of the OS itself, no package provides them
SYSTEM = {"doscalls", "kbdcalls", "mdm", "pmgpi", "pmmerge", "pmshapi",
          "pmwin", "pmwp", "sesmgr", "tcpip32"}

SUMMARY = {
    "qtbase": "Core libraries: Core, Network, SQL, D-Bus, XML, Test",
    "qtbase-gui": "GUI libraries: Gui, Widgets, PrintSupport, OS/2 platform plugin",
    "qtdeclarative": "QML and Qt Quick", "qtsvg": "SVG support",
    "qtmultimedia": "Multimedia and spatial audio",
    "qtpositioning": "Positioning", "qtcharts": "Charts",
    "qt5compat": "Qt 5 compatibility classes",
    "qtnetworkauth": "Network authorization (OAuth)",
    "qtshadertools": "Shader tools", "qtwebchannel": "WebChannel",
    "qtwebsockets": "WebSockets", "qtwebengine": "Chromium-based web engine",
    "qttools": "Designer, Linguist, Assistant and other tools",
    "qttranslations": "Translations", "examples": "Example programs",
}


def repo_of_name(name):
    low = name.lower()
    return next((r for k, r in RULES if k in low), "qtbase")


CACHE = {}


def read(f):
    if f not in CACHE:
        CACHE[f] = ZIP.read(MEMBERS[f])
    return CACHE[f]


def lx_imports(f):
    b = read(f)
    o = struct.unpack_from("<I", b, 0x3C)[0]
    t = o + struct.unpack_from("<I", b, o + 0x70)[0]
    mods = []
    for _ in range(struct.unpack_from("<I", b, o + 0x74)[0]):
        n = b[t]
        mods.append(b[t + 1:t + 1 + n].decode("latin1").lower())
        t += 1 + n
    return mods


files = sorted(MEMBERS)

sbom = {}
for f in files:
    if f.startswith("sbom/"):
        repo = os.path.basename(f).rsplit("-", 1)[0]
        for line in read(f).decode("utf-8", "replace").splitlines():
            if line.startswith("FileName: ./"):
                sbom[line.split("./", 1)[1].strip().lower()] = repo

# DLL base name -> repository. The 8.3 file name hides the module; the BLDLEVEL
# string ends in "@@<Module>".
dll_repo = {}
for f in files:
    if f.startswith("lib/") and f.lower().endswith(".dll"):
        data = read(f)
        m = re.search(rb"##1## [^\x00]*?@@([A-Za-z0-9_]+)", data)
        r = sbom.get(f.lower())
        if not r and m:
            r = repo_of_name(m.group(1).decode())
        if not r:
            print("no module for", f)
        dll_repo[os.path.basename(f)[:-4].lower()] = r

is_gui = {f for f in files
          if f.lower().endswith((".dll", ".exe"))
          and ("qt6gui" in lx_imports(f)
               or f.lower() == "lib/qt6gui.dll")}


def classify(f):
    """-> (repository, is_devel)"""
    low, parts = f.lower(), f.split("/")
    top, base = parts[0], parts[-1]
    stem, ext = os.path.splitext(base)
    ext = ext.lower()
    repo = sbom.get(low)
    if top == "examples":
        return "examples", False
    if top == "sbom":
        return base.rsplit("-", 1)[0], False
    if top == "translations":
        if parts[1] == "qtwebengine_locales":
            return "qtwebengine", False
        return "qttranslations", False
    if top == "resources":
        return "qtwebengine", False
    if top == "share":
        return ("qtwebchannel" if "webchannel" in parts else "qtbase"), False
    if top == "qml":
        # by import path: Qt/labs, QtQuick, QtQml, ... then the DLL itself
        sub = parts[1].lower()
        r = {"qt5compat": "qt5compat"}.get(sub) or repo_of_name(sub)
        return (r if r != "qtbase" else "qtdeclarative"), False
    if top == "plugins":
        if base.lower().startswith("qwebengi"):
            return "qtwebengine", False
        by_dir = {"multimedia": "qtmultimedia", "position": "qtpositioning",
                  "qmltooling": "qtdeclarative", "qmllint": "qtdeclarative",
                  "iconengines": "qtsvg"}
        if stem.lower() == "qsvg":
            return "qtsvg", False
        return by_dir.get(parts[1]) or repo or (
            "qttools" if parts[1] == "designer" else "qtbase"), False
    if top == "bin":
        if not repo:
            repo = next((r for p, r in EXE_RULES if re.match(p, stem.lower())), "qtbase")
        if repo == "qtwebengine":
            return repo, False
        if repo == "qttools":
            return repo, False
        return repo, True
    if top == "include":
        return repo_of_name(parts[1]), True
    if top == "lib":
        if ext == ".dll":
            return dll_repo[stem.lower()] or repo_of_name(stem), False
        if parts[1] == "cmake":
            if "plugin" in base.lower() and repo_of_name(base) != "qtbase":
                return repo_of_name(base), True
            return repo_of_name(parts[2]), True
        if ext == ".prl" and dll_repo.get(stem.lower()):
            return dll_repo[stem.lower()], True
        return repo or repo_of_name(stem), True
    if top == "metatypes":
        return repo_of_name(stem.split("_")[0]), True
    if top == "mkspecs" and len(parts) > 2 and parts[1] == "modules":
        return repo_of_name(stem), True
    if top == "modules":
        return repo_of_name(stem), True
    if top == "phrasebooks":
        return "qttools", True
    return "qtbase", True


pkg_of = {}
for f in files:
    repo, devel = classify(f)
    if repo == "qtbase" and not devel and f in is_gui:
        repo = "qtbase-gui"
    pkg_of[f] = repo + ("-devel" if devel else "")

contents = collections.defaultdict(list)
for f, p in pkg_of.items():
    contents[p].append(f)

# dependencies from import tables
provider = {os.path.basename(f)[:-4].lower(): p for f, p in pkg_of.items()
            if f.startswith("lib/") and f.lower().endswith(".dll")}
needs = collections.defaultdict(set)
ext = collections.defaultdict(set)
for f, p in pkg_of.items():
    # examples/ and qml/ hold DLLs that reuse library names; imports of those
    # names mean the library in lib/.
    if f.lower().endswith((".dll", ".exe")):
        for m in lx_imports(f):
            if m in provider:
                if provider[m] != p:
                    needs[p].add(provider[m])
            elif m not in SYSTEM and m not in {os.path.basename(x)[:-4].lower() for x in MEMBERS}:
                ext[p].add(DISK_NAME.get(m, m))

runtime = sorted(p for p in contents if not p.endswith("-devel"))
devel = sorted(p for p in contents if p.endswith("-devel"))
for d in devel:
    base = d[:-6]
    rt = [r for r in (base, base + "-gui") if r in contents]
    needs[d].update(rt)
    for r in rt:
        for dep in needs[r]:
            dd = dep.replace("-gui", "") + "-devel"
            if dd in contents and dd != d:
                needs[d].add(dd)


def quote(p):
    return '"%s"' % p if " " in p else p


# every directory -> set of packages below it
dir_pkgs = collections.defaultdict(set)
for f, p in pkg_of.items():
    parts = f.split("/")
    for i in range(len(parts)):
        dir_pkgs["/".join(parts[:i])].add(p)

os.makedirs(os.path.join(OUT, "SPECS", "files"), exist_ok=True)
for p, fs in contents.items():
    lines, done = [], set()
    if p == "qtbase":
        lines.append("%dir %{qt6dir}")
    for f in fs:
        parts = f.split("/")
        for i in range(1, len(parts) + 1):
            path = "/".join(parts[:i])
            if path in done:
                break
            if i == len(parts):
                lines.append(quote("%{qt6dir}/" + path))
            elif dir_pkgs[path] == {p}:
                # the whole directory is ours: list it once
                lines.append(quote("%{qt6dir}/" + path))
                done.add(path)
                break
            elif "%dir " + path not in done:
                done.add("%dir " + path)
                lines.append("%dir " + quote("%{qt6dir}/" + path))
    with open(os.path.join(OUT, "SPECS", "files", p + ".list"), "w", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")

S = []
w = S.append
w(f"""# GENERATED by tools/gen_spec.py - edit the generator, not this file.
# Qt6 for OS/2 / ArcaOS: repackaging of Paul Smedley's binary release.
# Nothing is compiled: the zip is installed as shipped, under %{{qt6dir}}.

%global qt6dir %{{_libdir}}/qt6
%global zipdate {ZIPDATE}
%global basedate {BASEDATE}

# Prebuilt LX binaries: never strip or scan them. The netlabs rpm-build has no
# check-files helper.
%global debug_package %{{nil}}
%global __os_install_post %{{nil}}
%global __check_files %{{nil}}
%global __strip /@unixroot/usr/bin/true.exe

Name:           qt6
Version:        {VERSION}
Release:        0.8.%{{zipdate}}%{{?dist}}
Summary:        Qt 6 for OS/2 (all runtime components)
License:        LGPLv3 or GPLv2 or GPLv3
Group:          System/Libraries
Vendor:         OS2World
URL:            https://smedley.id.au/
Source0:        qt6-%{{version}}-webengine-6.140.1-os2-%{{basedate}}.zip
Source1:        {PATCH_ZIP}
AutoReqProv:    no""")
full = lambda n: f"%{{name}}-{n}%{{?_isa}} = %{{version}}-%{{release}}"
for p in runtime:
    if p != "examples":
        w(f"Requires:       {full(p)}")
w("""
%description
Qt 6 for OS/2 and ArcaOS, ported by Paul Smedley. This package only pulls in
the runtime components.

%package devel
Summary:        Qt 6 development files (all components)
Group:          Development/Libraries
AutoReqProv:    no""")
for p in devel:
    w(f"Requires:       {full(p)}")
w("""
%description devel
Pulls in the development files and tools of every Qt 6 component.
""")

for p in runtime + devel:
    base = p[:-6] if p.endswith("-devel") else p
    summ = SUMMARY.get(base, base) + (" - development files" if p != base else "")
    group = "Development/Libraries" if p != base else (
        "Development/Languages" if p == "examples" else "System/Libraries")
    w(f"%package {p}\nSummary:        {summ}\nGroup:          {group}\nAutoReqProv:    no")
    if base == "qtwebengine":
        w("License:        (LGPLv3 or GPLv2 or GPLv3) and BSD")
    if p == "qtbase":
        w("Requires:       cube")
    deps = set(needs[p])
    if p == "examples":
        deps = {r for r in runtime if r != "examples"}
    for dep in sorted(deps):
        w(f"Requires:       {full(dep)}")
    for e in sorted(ext[p]):
        w(f"Requires:       %{{_libdir}}/{e}.dll")
    w(f"\n%description {p}\nQt 6 {summ}.\n")

w("""%prep
%setup -q -n qt6-6.12.x
# newer WebEngine DLL
unzip -o -q %{SOURCE1}
mv -f @PATCH_MEMBER@ @PATCH_PATH@

%build

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{qt6dir}
cp -R . %{buildroot}%{qt6dir}/

%clean
rm -rf %{buildroot}

%post -e qtbase
# add the Qt6 DLL folder to LIBPATH (backup of the first change: config.qt6)
cmd /c 'if not exist %%{os2_boot_drive}\\config.qt6 copy %%{os2_config_sys} %%{os2_boot_drive}\\config.qt6 > NUL'
%cube {ADDSTRING "%%UNIXROOT%%\\usr\\lib\\qt6\\lib;" IN "LIBPATH=" (FIRST IFNEW RS(%%) AFTER "%%UNIXROOT%%\\usr\\lib;"} %%{os2_config_sys} > NUL
echo "Qt6: LIBPATH updated in CONFIG.SYS. Reboot before using Qt 6."

%postun -e qtbase
if [ "$1" -eq 0 ]; then # (upon removal)
%cube {DELSTRING "%%UNIXROOT%%\\usr\\lib\\qt6\\lib;" IN "LIBPATH=" (FIRST IFNEW BEFORE RS(%%)} %%{os2_config_sys} > NUL
fi

%files

%files devel
""".replace("@PATCH_MEMBER@", PATCH_MEMBER).replace("@PATCH_PATH@", PATCH_PATH))
for p in runtime + devel:
    w(f"%files {p} -f %{{_specdir}}/files/{p}.list\n")
w(f"""%changelog
* Mon Dec 28 2026 Martin Iturbide <martiniturbide@gmail.com> {VERSION}-0.8.{ZIPDATE}
- New WebEngine DLL from the upstream (qt6weben-6.140.1-20261228).

* Sun Dec 27 2026 Martin Iturbide <martiniturbide@gmail.com> {VERSION}-0.7.20261227
- WebEngine DLL replaced again by the upstream (same file name, built 27 Dec).

* Sat Dec 26 2026 Martin Iturbide <martiniturbide@gmail.com> {VERSION}-0.6.20261227
- New WebEngine DLL (qt6weben-6.140.1-20261227) over the 20261217 release.

* Wed Dec 23 2026 Martin Iturbide <martiniturbide@gmail.com> {VERSION}-0.5.{BASEDATE}
- Add the LIBPATH entry after usr\\lib, so it no longer displaces the
  sequence the package manager expects at the front.

* Tue Dec 22 2026 Martin Iturbide <martiniturbide@gmail.com> {VERSION}-0.4.{BASEDATE}
- qtbase adds the DLL folder to LIBPATH and removes it on uninstall.

* Tue Dec 22 2026 Martin Iturbide <martiniturbide@gmail.com> {VERSION}-0.3.{BASEDATE}
- Add Vendor and Group.

* Tue Dec 22 2026 Martin Iturbide <martiniturbide@gmail.com> {VERSION}-0.2.{BASEDATE}
- Split into packages by Qt component.
""")
with open(os.path.join(OUT, "SPECS", "qt6.spec"), "w", newline="\n") as fh:
    fh.write("\n".join(S))

for p in runtime + devel:
    size = sum(MEMBERS[f].file_size for f in contents[p])
    print(f"{p:24} {len(contents[p]):5} files {size / 2**20:7.1f} MiB  "
          f"needs: {' '.join(sorted(needs[p]))}")
print("total", len(pkg_of), "of", len(files))
