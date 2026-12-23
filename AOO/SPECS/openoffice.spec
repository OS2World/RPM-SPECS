# Apache OpenOffice for OS/2 / ArcaOS: repackaging of a prebuilt program tree.
# The source zip is made from the upstream .7z with tools/make_source.py.

%global debug_package %{nil}
%global __os_install_post %{nil}
%global __check_files %{nil}
%global __strip /@unixroot/usr/bin/true.exe
%global aoodir %{_libdir}/openoffice

Name:           openoffice
Version:        4.1.16
Release:        1.ime_test2%{?dist}
Summary:        Apache OpenOffice office suite (IME test build)
License:        ASL 2.0 and others, see program/LICENSE and program/NOTICE
Group:          Applications/Productivity
Vendor:         OS2World
URL:            https://openoffice.apache.org
Source0:        openoffice-4.1.16-ime-test2.zip
Source1:        README-os2.txt
Source2:        CHANGES-os2.txt
AutoReqProv:    no
BuildRequires:  unzip

Requires:       %{_libdir}/apr-1.dll
Requires:       %{_libdir}/apru-1.dll
Requires:       %{_libdir}/crypto3.dll
Requires:       %{_libdir}/curl4.dll
Requires:       %{_libdir}/expat1.dll
Requires:       %{_libdir}/ft2lib.dll
Requires:       %{_libdir}/gcc1.dll
Requires:       %{_libdir}/gcrypt20.dll
Requires:       %{_libdir}/hunspel0.dll
Requires:       %{_libdir}/icuin.dll
Requires:       %{_libdir}/icuuc.dll
Requires:       %{_libdir}/jpeg8.dll
Requires:       %{_libdir}/libcn0.dll
Requires:       %{_libdir}/libcx0.dll
Requires:       %{_libdir}/mmap.dll
Requires:       %{_libdir}/nspr4.dll
Requires:       %{_libdir}/nss3.dll
Requires:       %{_libdir}/plc4.dll
Requires:       %{_libdir}/pthr01.dll
Requires:       %{_libdir}/python27.dll
Requires:       %{_libdir}/serf-1.dll
Requires:       %{_libdir}/smime3.dll
Requires:       %{_libdir}/stdcpp6.dll
Requires:       %{_libdir}/urpo.dll
Requires:       %{_libdir}/xml22.dll
Requires:       %{_libdir}/xslt1.dll
Requires:       %{_libdir}/z1.dll

%description
Apache OpenOffice: Writer, Calc, Impress, Draw, Base and Math. This is the
"IME test 2" build published by netlabs.org. UCLIP.DLL must be on LIBPATH.

%prep
%setup -q -n openoffice
cp %{SOURCE1} %{SOURCE2} .

%build

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{aoodir} %{buildroot}%{_datadir}/doc/%{name}
mv README-os2.txt CHANGES-os2.txt %{buildroot}%{_datadir}/doc/%{name}/
cp -R . %{buildroot}%{aoodir}/

%clean
rm -rf %{buildroot}

%post
if [ "$1" -gt 1 ]; then # (upon update)
    %wps_object_delete_all
fi
%wps_object_create_begin
AOO_FOLDER:WPFolder|OpenOffice|<WP_APPSFOLDER>|TITLE=OpenOffice;OPEN=ICON;
AOO_MAIN:WPProgram|OpenOffice|<AOO_FOLDER>|EXENAME=((%{aoodir}/program/soffice.exe));STARTUPDIR=((%{aoodir}/program));
AOO_WRITER:WPProgram|Writer|<AOO_FOLDER>|EXENAME=((%{aoodir}/program/swriter.exe));STARTUPDIR=((%{aoodir}/program));
AOO_CALC:WPProgram|Calc|<AOO_FOLDER>|EXENAME=((%{aoodir}/program/scalc.exe));STARTUPDIR=((%{aoodir}/program));
AOO_IMPRESS:WPProgram|Impress|<AOO_FOLDER>|EXENAME=((%{aoodir}/program/simpress.exe));STARTUPDIR=((%{aoodir}/program));
AOO_DRAW:WPProgram|Draw|<AOO_FOLDER>|EXENAME=((%{aoodir}/program/sdraw.exe));STARTUPDIR=((%{aoodir}/program));
AOO_BASE:WPProgram|Base|<AOO_FOLDER>|EXENAME=((%{aoodir}/program/sbase.exe));STARTUPDIR=((%{aoodir}/program));
AOO_MATH:WPProgram|Math|<AOO_FOLDER>|EXENAME=((%{aoodir}/program/smath.exe));STARTUPDIR=((%{aoodir}/program));
AOO_README_OS2:WPShadow|README OS2|<AOO_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/README-os2.txt));
AOO_README:WPShadow|README|<AOO_FOLDER>|SHADOWID=((%{aoodir}/readme.txt));
AOO_LICENSE:WPShadow|LICENSE|<AOO_FOLDER>|SHADOWID=((%{aoodir}/program/LICENSE));
AOO_CHANGES:WPShadow|CHANGES|<AOO_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/CHANGES-os2.txt));
AOO_DESKTOP:WPShadow|OpenOffice|<WP_DESKTOP>|SHADOWID=<AOO_MAIN>;
%wps_object_create_end

%postun
if [ "$1" -eq 0 ]; then # (upon removal)
    %wps_object_delete_all
fi

%files
%{aoodir}
%{_datadir}/doc/%{name}

%changelog
* Wed Dec 23 2026 Martin Iturbide <martiniturbide@gmail.com> 4.1.16-1.ime_test2
- First package.
