# VLC media player for OS/2 / ArcaOS: repackaging of KO Myung-Hun's Qt5 build.

%global debug_package %{nil}
%global __os_install_post %{nil}
%global __check_files %{nil}
%global __strip /@unixroot/usr/bin/true.exe
# rpm's pkg-config dependency script is not installed
%global __pkgconfig_path ^$

Name:           vlc
Version:        3.0.23
Release:        1%{?dist}
Summary:        VLC media player (Qt 5 interface)
License:        GPLv2+ and LGPLv2+
Group:          Applications/Multimedia
Vendor:         OS2World
URL:            https://github.com/komh/vlc-os2
Source0:        vlc-3.0.23-qt5.zip
Source1:        README-os2.txt
Source2:        COPYING
Source3:        COPYING.LIB
AutoReqProv:    no
BuildRequires:  unzip

Requires:       libc >= 1:0.1.13
Requires:       %{_libdir}/libcn0.dll
Requires:       %{_libdir}/libc066.dll
Requires:       %{_libdir}/libcx0.dll
Requires:       %{_libdir}/gcc1.dll
Requires:       %{_libdir}/ssp0.dll
Requires:       %{_libdir}/stdcpp6.dll
Requires:       %{_libdir}/jpeg8.dll
Requires:       %{_libdir}/idn11.dll
Requires:       %{_libdir}/crypto11.dll
Requires:       qt5-qtbase >= 5.15.2
Requires:       qt5-qtbase-gui >= 5.15.2
Requires:       qt5-qtsvg >= 5.15.2

%description
VLC plays video and audio files, discs and network streams. This is the OS/2
port of VLC 3.0.23 by KO Myung-Hun, with the Qt 5 interface. The interface is
experimental: upstream reports GUI bugs in the Qt 5 build.

%package devel
Summary:        Headers and libraries for libVLC and VLC plugins
Requires:       %{name} = %{version}-%{release}

%description devel
Headers, import libraries, pkg-config files and libVLC samples.

%prep
%setup -q -n vlc2
cp %{SOURCE1} %{SOURCE2} %{SOURCE3} .
# the archive is built for /@unixroot/usr/local; the package installs in /usr
sed -i 's,^prefix=.*,prefix=/@unixroot/usr,' lib/pkgconfig/*.pc

%build

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_bindir} %{buildroot}%{_libdir}/pkgconfig \
  %{buildroot}%{_includedir} %{buildroot}%{_datadir} %{buildroot}%{_docdir}/%{name}
# VLC finds plugins and data relative to vlccore.dll (lib\vlc and lib\..\share),
# so the standard layout works and the DLLs are already on LIBPATH.
cp -p bin/vlc.exe %{buildroot}%{_bindir}/
cp -p lib/*.dll %{buildroot}%{_libdir}/
cp -Rp lib/vlc %{buildroot}%{_libdir}/
find %{buildroot}%{_libdir}/vlc -name '*.a' -delete
find %{buildroot}%{_libdir}/vlc -name '*.la' -delete
# written by vlc-cache-gen at install time; listed so removal deletes it
touch %{buildroot}%{_libdir}/vlc/plugins/plugins.dat
cp -Rp share/vlc share/locale share/man share/icons share/applications \
  share/metainfo %{buildroot}%{_datadir}/
cp -p bin/vlc.ico %{buildroot}%{_datadir}/vlc/vlc.ico
sed -i 's,/@unixroot/vlc2/bin/,%{_bindir}/,' \
  %{buildroot}%{_datadir}/applications/vlc.desktop
cp -p readme.eng readme.kor README-os2.txt src.zip %{buildroot}%{_docdir}/%{name}/
cp -p share/doc/vlc/fortunes.txt %{buildroot}%{_docdir}/%{name}/
cp -Rp share/doc/vlc/lua share/doc/vlc/libvlc %{buildroot}%{_docdir}/%{name}/
# development files
cp -Rp include/vlc %{buildroot}%{_includedir}/
cp -p lib/*.a %{buildroot}%{_libdir}/
cp -p lib/pkgconfig/*.pc %{buildroot}%{_libdir}/pkgconfig/

%clean
rm -rf %{buildroot}

%post
%{_libdir}/vlc/vlc-cache-gen.exe %{_libdir}/vlc/plugins > NUL 2>&1 || :
if [ "$1" -gt 1 ]; then # (upon update)
    %wps_object_delete_all
fi
%wps_object_create_begin
VLC_FOLDER:WPFolder|VLC media player|<WP_APPSFOLDER>|TITLE=VLC media player;OPEN=ICON;
VLC_EXE:WPProgram|VLC|<VLC_FOLDER>|EXENAME=((%{_bindir}/vlc.exe));ICONFILE=((%{_datadir}/vlc/vlc.ico));
VLC_README_OS2:WPShadow|README OS2|<VLC_FOLDER>|SHADOWID=((%{_docdir}/%{name}/README-os2.txt));
VLC_README:WPShadow|README|<VLC_FOLDER>|SHADOWID=((%{_docdir}/%{name}/readme.eng));
VLC_LICENSE:WPShadow|LICENSE|<VLC_FOLDER>|SHADOWID=((%{_datadir}/licenses/%{name}/COPYING));
VLC_URL_HOME:WPUrl|VLC Web Page|<VLC_FOLDER>|URL=https://www.videolan.org/vlc/;
VLC_URL_OS2:WPUrl|VLC for OS2 issues|<VLC_FOLDER>|URL=https://github.com/komh/vlc-os2/issues;
VLC_DESKTOP:WPShadow|VLC|<WP_DESKTOP>|SHADOWID=<VLC_EXE>;
%wps_object_create_end

%postun
if [ "$1" -eq 0 ]; then # (upon removal)
    %wps_object_delete_all
fi

%files
%license COPYING COPYING.LIB
%{_bindir}/vlc.exe
%{_libdir}/vlc.dll
%{_libdir}/vlccore.dll
%{_libdir}/dvdcss2.dll
%{_libdir}/snapwrap.dll
%dir %{_libdir}/vlc
%{_libdir}/vlc/vlc-cache-gen.exe
%{_libdir}/vlc/lua
%dir %{_libdir}/vlc/plugins
%{_libdir}/vlc/plugins/*/
%ghost %{_libdir}/vlc/plugins/plugins.dat
%{_datadir}/vlc
%{_datadir}/locale/*/LC_MESSAGES/vlc.mo
%{_datadir}/man/man1/vlc*
%{_datadir}/icons/hicolor/*/apps/vlc*
%{_datadir}/applications/vlc.desktop
%{_datadir}/metainfo/org.videolan.vlc.appdata.xml
%dir %{_docdir}/%{name}
%{_docdir}/%{name}/readme.eng
%{_docdir}/%{name}/readme.kor
%{_docdir}/%{name}/README-os2.txt
%{_docdir}/%{name}/src.zip
%{_docdir}/%{name}/fortunes.txt
%{_docdir}/%{name}/lua

%files devel
%{_includedir}/vlc
%{_libdir}/vlc_dll.a
%{_libdir}/vlccore_dll.a
%{_libdir}/pkgconfig/libvlc.pc
%{_libdir}/pkgconfig/vlc-plugin.pc
%{_docdir}/%{name}/libvlc

%changelog
* Wed Dec 23 2026 Martin Iturbide <martiniturbide@gmail.com> 3.0.23-1
- First package.
