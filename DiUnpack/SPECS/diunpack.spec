# DiUnpack: repackaging of the IBM disk image unpacker binary.

%global debug_package %{nil}
%global __os_install_post %{nil}
%global __check_files %{nil}
%global __strip /@unixroot/usr/bin/true.exe

Name:           diunpack
Version:        3.04b
Release:        1%{?dist}
Summary:        Unpacks OS/2 disk image files to a directory
License:        Proprietary (Copyright IBM Corp., no license text)
Group:          Applications/Archiving
Vendor:         OS2World
URL:            https://hobbesgram.org/download/os2/util-12/file-4/Diunpack_3-04b.zip
Source0:        Diunpack_3-04b.zip
Source1:        README-os2.txt
AutoReqProv:    no
BuildRequires:  unzip

%description
DiUnpack reads the disk images created with IBM SAVEDSKF and lists or
extracts their files straight to a directory, without a diskette or a RAM
disk. It is a command line program: diunpack imagefile [-options].
It does no CRC checking while reading the images.

%prep
%setup -q -c -T
unzip -qo %{SOURCE0}
cp %{SOURCE1} .

%build

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_bindir} %{buildroot}%{_datadir}/doc/%{name}
cp -p diunpack.exe %{buildroot}%{_bindir}/
cp -p diunpack.doc file_id.diz README-os2.txt %{buildroot}%{_datadir}/doc/%{name}/

%clean
rm -rf %{buildroot}

%post
if [ "$1" -gt 1 ]; then # (upon update)
    %wps_object_delete_all
fi
%wps_object_create_begin
DIUNPACK_FOLDER:WPFolder|DiUnpack|<WP_APPSFOLDER>|TITLE=DiUnpack;OPEN=ICON;
DIUNPACK_CMD:WPProgram|DiUnpack command line|<DIUNPACK_FOLDER>|EXENAME=*;PARAMETERS=/K diunpack.exe -?;
DIUNPACK_DOC:WPShadow|DiUnpack manual|<DIUNPACK_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/diunpack.doc));
DIUNPACK_README_OS2:WPShadow|README OS2|<DIUNPACK_FOLDER>|SHADOWID=((%{_datadir}/doc/%{name}/README-os2.txt));
%wps_object_create_end

%postun
if [ "$1" -eq 0 ]; then # (upon removal)
    %wps_object_delete_all
fi

%files
%{_bindir}/diunpack.exe
%{_datadir}/doc/%{name}

%changelog
* Thu Dec 24 2026 Martin Iturbide <martiniturbide@gmail.com> 3.04b-1
- First package.
