@echo off
rem Build the Qt6 RPMs on ArcaOS. Run from any directory; log in build.log.
set TOP=D:/Projects/RPM/Qt6
rem UNIXROOT is not set in ssh sessions; change the drive if yours differs.
set UNIXROOT=C:
rem With the default TZ, %%changelog parsing made sh fail to open the %%prep script.
set TZ=UTC0
set PATH=%UNIXROOT%\usr\bin;%PATH%
rpmbuild -bb --target=pentium4 --define "_sourcedir %TOP%/download" --define "_specdir %TOP%/SPECS" --define "_rpmdir %TOP%/RPMS" --define "_builddir C:/rpmbuild/BUILD" --define "_buildrootdir C:/rpmbuild/BUILDROOT" %TOP%/SPECS/qt6.spec > D:\Projects\RPM\Qt6\build.log 2>&1
if errorlevel 1 echo FAILED - see build.log
type D:\Projects\RPM\Qt6\build.log
