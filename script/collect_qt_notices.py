#!/usr/bin/env python3
"""Collect Qt metadata, licenses and third-party notices into the target distribution."""
import argparse
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('publish', type=Path)
    p.add_argument('--rid', required=True, choices=['win-x64', 'win-arm64', 'linux-x64', 'linux-arm64', 'osx-arm64'])
    p.add_argument('--qt-version-file', type=Path, required=True, help='Qt version reported by CMake')
    a = p.parse_args()
    version = a.qt_version_file.read_text().strip()
    if not re.fullmatch(r'6\.\d+\.\d+', version):
        p.error('Expected a Qt 6 build version')
    plugin = {'win': 'qwindows', 'linux': 'libqxcb', 'osx': 'libqcocoa'}[a.rid.split('-')[0]]
    destination = a.publish / 'ThirdPartyLicenses'
    destination.mkdir(parents=True, exist_ok=True)
    records = [
        {
            "name": "qt6",
            "version": version,
            "license": "LGPL-3.0-only OR GPL-3.0-only",
            "source": "https://www.qt.io/",
            "modules": ["QtCore", "QtGui", "QtWidgets", "QtNetwork"],
            "plugins": [f"platforms/{plugin}"]
        }
    ]
    upstream = destination / 'upstream'
    upstream.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / 'licenses/qt', upstream, dirs_exist_ok=True)
    if not a.rid.startswith('osx-'):
        for name in ('aws-lc', 'aws-lc-rs'):
            shutil.copy2(ROOT / 'licenses' / f'{name}.txt', destination)
    (destination / 'packages.json').write_text(json.dumps(records, indent=2) + '\n')
    print(f'Collected Qt third-party notices for {a.rid}')


if __name__ == '__main__':
    main()
