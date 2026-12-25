# FT: File Type Modifier, a REXX script by Lachlan O'Dea.

%global debug_package %{nil}
%global __os_install_post %{nil}
%global __check_files %{nil}
%global __strip /@unixroot/usr/bin/true.exe

Name:           ft
Version:        1.0
Release:        1%{?dist}
Summary:        Command line editor for OS/2 file types (.TYPE attribute)
License:        Freeware
Group:          Applications/File
Vendor:         OS2World
URL:            https://hobbesgram.org/download/os2/util-12/wps-2/FT_1-0.zip
Source0:        FT_1-0.zip
Source1:        README-os2.txt
BuildArch:      noarch
AutoReqProv:    no
BuildRequires:  unzip

%description
FT.CMD adds, removes and sets the default of the file types of files, using
the .TYPE extended attribute. It accepts wildcards and can search
subdirectories. Type names can be abbreviated.

%prep
%setup -q -c -T
unzip -qo %{SOURCE0}
cp %{SOURCE1} .

%build

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_bindir} %{buildroot}%{_datadir}/doc/%{name}
cp -p projects/rexx/FT.CMD %{buildroot}%{_bindir}/ft.cmd
cp -p projects/rexx/FT.TXT README-os2.txt %{buildroot}%{_datadir}/doc/%{name}/

%clean
rm -rf %{buildroot}

%post
if [ "$1" -gt 1 ]; then # (upon update)
    %wps_object_delete_all
fi
%wps_object_create_begin
FT_FOLDER:WPFolder|FT File Type Modifier|<WP_APPSFOLDER>|TITLE=FT File Type Modifier;OPEN=ICON;
FT_CMD:WPProgram|FT command line|<FT_FOLDER>|EXENAME=*;PARAMETERS=/K ft.cmd /?;
FT_DOC:WPShadow|FT manual|<FT_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/FT.TXT));
FT_README_OS2:WPShadow|README OS2|<FT_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/README-os2.txt));
%wps_object_create_end

%postun
if [ "$1" -eq 0 ]; then # (upon removal)
    %wps_object_delete_all
fi

%files
%{_bindir}/ft.cmd
%{_datadir}/doc/%{name}

%changelog
* Fri Dec 25 2026 Martin Iturbide <martiniturbide@gmail.com> 1.0-1
- First package.
