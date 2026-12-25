DiUnpack 3.04b for OS/2 - RPM package
=====================================

Unpacks the files of a disk image (made with IBM SAVEDSKF) straight to a
directory, without a diskette or a RAM disk.

Use it from any OS/2 command prompt:

  diunpack 144.dsk                    extract to the current directory
  diunpack 144.dsk -l                 list the files only
  diunpack 144.dsk -d e:\install      extract to e:\install
  diunpack 144.dsk -x test.smp        extract one file
  diunpack -?                         help

Warning (from diunpack.doc): DiUnpack was an unfinished IBM internal project
and does no CRC checking while reading an image. A damaged image can give a
damaged file without any error message.

DiUnpack is Copyright (C) IBM Corporation 1995, 1996. The original archive
carries no license text.

Package source: https://github.com/OS2World/RPM-SPECS
