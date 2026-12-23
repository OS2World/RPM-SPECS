# IBM Theseus4 memory analyzer for OS/2: repackaging of IBM's self-extracting zip.

%global debug_package %{nil}
%global __os_install_post %{nil}
%global __check_files %{nil}
%global __strip /@unixroot/usr/bin/true.exe
%global appdir %{_libdir}/theseus

Name:           theseus
Version:        4.001
Release:        1%{?dist}
Summary:        IBM Theseus4 memory analyzer for OS/2
License:        Proprietary (Copyright IBM Corp., provided as is)
Group:          Development/Tools
Vendor:         OS2World
URL:            https://hobbesgram.org/download/os2/util-12/memory/Theseus_4-001.exe
Source0:        Theseus_4-001.exe
Source1:        README-os2.txt
AutoReqProv:    no
BuildRequires:  unzip

%description
Theseus4 shows how OS/2 memory is used: by process, working sets, memory
leaks, memory contents and system control blocks. It needs no device driver.
It comes with the THESEUS0 and THESEUS1 DLLs (C and REXX functions), the
GETRAM and GETWS command line tools and sample REXX scripts.

%prep
%setup -q -c -T
unzip -qo %{SOURCE0}
cp %{SOURCE1} .

%build

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_libdir} %{buildroot}%{appdir} %{buildroot}%{_datadir}/doc/%{name}
# the DLLs go to usr\lib, which is on LIBPATH, so the program and the REXX
# scripts find them from any directory
mv theseus0.dll theseus1.dll %{buildroot}%{_libdir}/
mv README-os2.txt %{buildroot}%{_datadir}/doc/%{name}/
cp -p * %{buildroot}%{appdir}/
# error logs written by the programs; listed so removal deletes them
touch %{buildroot}%{appdir}/t3errlog.log %{buildroot}%{appdir}/t4errlog.log

%clean
rm -rf %{buildroot}

%post
if [ "$1" -gt 1 ]; then # (upon update)
    %wps_object_delete_all
fi
%wps_object_create_begin
THESEUS_FOLDER:WPFolder|Theseus|<WP_APPSFOLDER>|TITLE=Theseus;OPEN=ICON;
THESEUS_EXE:WPProgram|Theseus4|<THESEUS_FOLDER>|EXENAME=((%{appdir}/theseus4.exe));STARTUPDIR=((%{appdir}));ICONFILE=((%{appdir}/theseus4.ico));
THESEUS_INF:WPShadow|Theseus Manual|<THESEUS_FOLDER>|SHADOWID=((%{appdir}/theseus4.inf));
THESEUS_README:WPShadow|README|<THESEUS_FOLDER>|SHADOWID=((%{appdir}/readme));
THESEUS_README_OS2:WPShadow|README OS2|<THESEUS_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/README-os2.txt));
THESEUS_DESKTOP:WPShadow|Theseus4|<WP_DESKTOP>|SHADOWID=<THESEUS_EXE>;
%wps_object_create_end

%postun
if [ "$1" -eq 0 ]; then # (upon removal)
    %wps_object_delete_all
fi

%files
%{_libdir}/theseus0.dll
%{_libdir}/theseus1.dll
%dir %{appdir}
%{appdir}/*
%ghost %{appdir}/t3errlog.log
%ghost %{appdir}/t4errlog.log
%{_datadir}/doc/%{name}

%changelog
* Wed Dec 23 2026 Martin Iturbide <martiniturbide@gmail.com> 4.001-1
- First package.
