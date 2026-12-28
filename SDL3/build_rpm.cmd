@echo off
rem Build the SDL3 RPMs on ArcaOS. Run from any directory; log in build.log.
set TOP=D:/Projects/RPM/SDL3
rem UNIXROOT is not set in ssh sessions; change the drive if yours differs.
set UNIXROOT=C:
rem With the default TZ, %%changelog parsing made sh fail to open the %%prep script.
set TZ=UTC0
set PATH=%UNIXROOT%\usr\bin;%PATH%
rpmbuild -bb --target=pentium4 --define "_sourcedir %TOP%/SOURCES" --define "_rpmdir %TOP%/RPMS" --define "_builddir C:/rpmbuild/BUILD" --define "_buildrootdir C:/rpmbuild/BUILDROOT" %TOP%/SPECS/SDL3.spec > D:\Projects\RPM\SDL3\build.log 2>&1
if errorlevel 1 echo FAILED - see build.log
type D:\Projects\RPM\SDL3\build.log
