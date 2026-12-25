# AssoEdit: repackaging of the 2.1.2 binaries. Same name and file layout as the
# earlier AssoEdit-2.1.2-1 package, so that this release upgrades it.

%global debug_package %{nil}
%global __os_install_post %{nil}
%global __check_files %{nil}
%global __strip /@unixroot/usr/bin/true.exe

Name:           AssoEdit
Version:        2.1.2
Release:        2%{?dist}
Summary:        Editor for Workplace Shell file associations
License:        Freeware
Group:          Applications/System
Vendor:         OS2World
URL:            https://github.com/OS2World/UTIL-SYSTEM-AssoEdit
Source0:        AssociationEditor_2-1-2.zip
Source1:        README-os2.txt
AutoReqProv:    no
BuildRequires:  unzip

%description
AssoEdit shows and changes the associations set for file filters and type
filters. You can add and remove associations, change the default ones and add
new file types. It needs WPTOOLS.DLL, which ArcaOS includes.

%prep
%setup -q -c -T
unzip -qo %{SOURCE0}
cp %{SOURCE1} .

%build

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_bindir} %{buildroot}%{_datadir}/os2/help %{buildroot}%{_datadir}/doc/%{name}-%{version}
cp -p assoedit/ASSOEDIT.exe %{buildroot}%{_bindir}/ASSOEDIT.exe
cp -p assoedit/ASSOEDIT.ICO %{buildroot}%{_bindir}/ASSOEDIT.ico
cp -p assoedit/assoedit.hlp %{buildroot}%{_datadir}/os2/help/ASSOEDIT.hlp
cp -p assoedit/ASSOEDIT.TXT %{buildroot}%{_datadir}/doc/%{name}-%{version}/ASSOEDIT.txt
cp -p README-os2.txt %{buildroot}%{_datadir}/doc/%{name}-%{version}/

%clean
rm -rf %{buildroot}

%post
if [ "$1" -gt 1 ]; then # (upon update)
    %wps_object_delete_all
fi
%wps_object_create_begin
ASSOEDIT_FOLDER:WPFolder|AssoEdit|<WP_APPSFOLDER>|TITLE=AssoEdit;OPEN=ICON;
ASSOEDIT_EXE:WPProgram|AssoEdit|<ASSOEDIT_FOLDER>|EXENAME=((%{_bindir}/ASSOEDIT.exe));STARTUPDIR=((%{_bindir}));ICONFILE=((%{_bindir}/ASSOEDIT.ico));
ASSOEDIT_HELP:WPProgram|AssoEdit help|<ASSOEDIT_FOLDER>|EXENAME=view.exe;PARAMETERS=((%{_datadir}/os2/help/ASSOEDIT.hlp));
ASSOEDIT_TXT:WPShadow|README|<ASSOEDIT_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}-%{version}/ASSOEDIT.txt));
ASSOEDIT_README_OS2:WPShadow|README OS2|<ASSOEDIT_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}-%{version}/README-os2.txt));
ASSOEDIT_URL:WPUrl|AssoEdit on GitHub|<ASSOEDIT_FOLDER>|URL=https://github.com/OS2World/UTIL-SYSTEM-AssoEdit;
ASSOEDIT_DESKTOP:WPShadow|AssoEdit|<WP_DESKTOP>|SHADOWID=<ASSOEDIT_EXE>;
%wps_object_create_end

%postun
if [ "$1" -eq 0 ]; then # (upon removal)
    %wps_object_delete_all
fi

%files
%{_bindir}/ASSOEDIT.exe
%{_bindir}/ASSOEDIT.ico
%{_datadir}/os2/help/ASSOEDIT.hlp
%{_datadir}/doc/%{name}-%{version}

%changelog
* Fri Dec 25 2026 Martin Iturbide <martiniturbide@gmail.com> 2.1.2-2
- Folder under Installed Software with help, readmes and project link.
- Desktop object is now a shadow of the program in that folder.
