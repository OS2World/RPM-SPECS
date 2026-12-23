"""Repack the upstream .7z as the zip used by the spec (ArcaOS has no 7-Zip
by default). Run on Windows 10 or later, whose tar.exe reads 7z archives.

usage: python tools\\make_source.py   (from the AOO folder)
"""
import os
import subprocess
import tempfile
import zipfile

SOURCE = os.path.abspath('download/AOO_OS2-4.1.16-IME-test2.7z')
TARGET = os.path.abspath('SOURCES/openoffice-4.1.16-ime-test2.zip')
TOP = 'OpenOffice 4'
TAR = os.path.join(os.environ['SystemRoot'], 'System32', 'tar.exe')

with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([TAR, '-xf', SOURCE], cwd=tmp, check=True)
    base = os.path.join(tmp, TOP)
    with zipfile.ZipFile(TARGET, 'w', zipfile.ZIP_DEFLATED) as out:
        for root, dirs, files in os.walk(base):
            for name in dirs + files:
                path = os.path.join(root, name)
                inside = os.path.relpath(path, base).replace(os.sep, '/')
                out.write(path, 'openoffice/' + inside)
