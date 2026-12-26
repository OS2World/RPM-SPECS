# Dooble web browser for OS/2 / ArcaOS: repackaging of a prebuilt Dooble.exe.

%global debug_package %{nil}
%global __os_install_post %{nil}
%global __check_files %{nil}
%global __strip /@unixroot/usr/bin/true.exe

Name:           dooble
Version:        2026.12.25
Release:        1%{?dist}
Summary:        Dooble web browser
License:        BSD
Group:          Applications/Internet
Vendor:         OS2World
URL:            https://github.com/textbrowser/dooble
Source0:        dooble-2026-12-25-Qt6_12.zip
Source1:        LICENSE
Source2:        README-os2.txt
Source3:        CHANGES-os2.txt
# icon resource made from dooble.png with tools/png2ico.py
Source4:        dooble.res
AutoReqProv:    no

# Built against Qt 6.12.
Requires:       qt6-qtbase%{?_isa} >= 6.12.1
Requires:       qt6-qtbase-gui%{?_isa} >= 6.12.1
Requires:       qt6-qtdeclarative%{?_isa} >= 6.12.1
Requires:       qt6-qtcharts%{?_isa} >= 6.12.1
Requires:       qt6-qtwebengine%{?_isa} >= 6.12.1
Requires:       %{_libdir}/gcc1.dll
Requires:       %{_libdir}/libcn0.dll
Requires:       %{_libdir}/libcx0.dll

%description
Dooble is a web browser built on Qt WebEngine. It needs the Qt 6 lib
directory on LIBPATH.

%prep
%setup -q -c
cp %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} .

%build
# replace the icon (the only resource in the exe) with the transparent one
# rc.exe needs its message file, and DPATH is unset in some sessions
cp %{os2_boot_drive}/OS2/RCPP.ERR .
%{os2_boot_drive}/OS2/rc.exe dooble.res dooble.exe

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_bindir}
# lowercase, as in the earlier dooble RPM: with a case-only rename, an upgrade
# removes the "old" file, which on OS/2 is the new one.
cp dooble.exe %{buildroot}%{_bindir}/dooble.exe
mkdir -p %{buildroot}%{_datadir}/doc/%{name}
cp README-os2.txt CHANGES-os2.txt %{buildroot}%{_datadir}/doc/%{name}/

%clean
rm -rf %{buildroot}

%post
if [ "$1" -gt 1 ]; then # (upon update)
    %wps_object_delete_all
fi
%wps_object_create_begin
DOOBLE_FOLDER:WPFolder|Dooble|<WP_APPSFOLDER>|TITLE=Dooble;OPEN=ICON;
DOOBLE_EXE:WPProgram|Dooble|<DOOBLE_FOLDER>|EXENAME=((%{_bindir}/dooble.exe));
DOOBLE_README:WPShadow|README|<DOOBLE_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/README-os2.txt));
DOOBLE_LICENSE:WPShadow|LICENSE|<DOOBLE_FOLDER>|SHADOWID=((%{_datadir}/licenses/%{name}/LICENSE));
DOOBLE_CHANGES:WPShadow|CHANGES|<DOOBLE_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/CHANGES-os2.txt));
DOOBLE_URL_FORUM:WPUrl|Dooble (QT6) os2world.com|<DOOBLE_FOLDER>|URL=https://www.os2world.com/forum/index.php?topic=3709.0;
DOOBLE_URL_HOME:WPUrl|Dooble Web Page|<DOOBLE_FOLDER>|URL=https://github.com/textbrowser/dooble;
DOOBLE_URL_QT6:WPUrl|QT6 netlabs.org|<DOOBLE_FOLDER>|URL=https://trac.netlabs.org/qtapps/wiki/Qt6%%20Application;
DOOBLE_DESKTOP:WPShadow|Dooble|<WP_DESKTOP>|SHADOWID=<DOOBLE_EXE>;
%wps_object_create_end

%postun
if [ "$1" -eq 0 ]; then # (upon removal)
    %wps_object_delete_all
fi

%files
%license LICENSE
%{_bindir}/dooble.exe
%{_datadir}/doc/%{name}

%changelog
* Sat Dec 26 2026 Martin Iturbide <martiniturbide@gmail.com> 2026.12.25-1
- Dooble 2026.12.25, built against Qt 6.12.

* Wed Dec 23 2026 Martin Iturbide <martiniturbide@gmail.com> 2026.10.17-5
- Transparent program icon; CHANGES file and web page objects in the folder.

* Tue Dec 22 2026 Martin Iturbide <martiniturbide@gmail.com> 2026.10.17-4
- Desktop icon; folder in Installed Software with program, README and licence.

* Tue Dec 22 2026 Martin Iturbide <martiniturbide@gmail.com> 2026.10.17-3
- Add Vendor and Group; put the program objects in OS2World Apps.

* Tue Dec 22 2026 Martin Iturbide <martiniturbide@gmail.com> 2026.10.17-2
- Install as dooble.exe so upgrading from dooble 2022 keeps the program.

* Tue Dec 22 2026 Martin Iturbide <martiniturbide@gmail.com> 2026.10.17-1
- First package.
