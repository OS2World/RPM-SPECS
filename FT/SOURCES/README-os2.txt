FT 1.0 (File Type Modifier) - RPM package
=========================================

A REXX script by Lachlan O'Dea (1994) that adds, removes and sets the default
of the file types (the .TYPE extended attribute) of one or many files.

Use it from any OS/2 command prompt:

  ft /?                                   help
  ft myfile.txt /a "Plain Text" /l        add a type and list the types
  ft *.wav /a "Digital Audio" /s /l       all .wav files, with subdirectories
  ft myfile.txt /r "Plain Text" /l        remove a type

Type names go in quotation marks. See FT.TXT for the full description.

License (from FT.TXT): "You can copy FT as much as you want."

Package source: https://github.com/OS2World/RPM-SPECS
