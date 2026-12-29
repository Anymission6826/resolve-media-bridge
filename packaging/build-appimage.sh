#!/usr/bin/env bash
# Builds Resolve_Media_Bridge-x86_64.AppImage. Needs Python 3 with venv, and curl.
# FFmpeg is not bundled; the AppImage uses the one installed in the system.
set -euo pipefail
cd "$(dirname "$0")/.."

rm -rf build dist
mkdir -p build
python3 -m venv build/venv
build/venv/bin/pip install --quiet PySide6 pyinstaller
build/venv/bin/pyinstaller --noconfirm --windowed --log-level WARN \
    --name resolve-media-bridge --specpath build --workpath build/work \
    --distpath build/dist resolve_media_bridge.py

appdir=build/AppDir
mkdir -p "$appdir/usr/lib" dist
cp -a build/dist/resolve-media-bridge "$appdir/usr/lib/"
cp packaging/resolve-media-bridge.desktop packaging/resolve-media-bridge.svg "$appdir/"
ln -s usr/lib/resolve-media-bridge/resolve-media-bridge "$appdir/AppRun"

curl -fsSL -o build/appimagetool \
    https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-x86_64.AppImage
chmod +x build/appimagetool
ARCH=x86_64 build/appimagetool --appimage-extract-and-run \
    "$appdir" dist/Resolve_Media_Bridge-x86_64.AppImage
