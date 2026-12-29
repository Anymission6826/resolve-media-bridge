# Resolve Media Bridge

English · [Čeština](README.cs.md)

The free edition of DaVinci Resolve on Linux cannot decode H.264, H.265 or AAC. Resolve Media Bridge converts your videos to DNxHR and your audio files to WAV, then imports them into the Resolve project you choose.

![Screenshot](docs/screenshot.png)

## Features

- Drag and drop video or audio files, pick a project, done
- Audio (M4A, AAC, MP3, FLAC, Ogg, Opus, WMA, AMR, WAV and more) becomes 48 kHz 24-bit WAV; for audio files with several tracks only the first is kept
- DNxHR LB (default), SQ, HQ and HQX 10-bit
- Variable frame rate is converted to a constant one; all audio tracks are kept
- One converted file is shared between projects
- Progress, speed, time left and a free-space check
- Original files are never modified
- 8 languages: English, Čeština, Slovenčina, Deutsch, Polski, Español, Français, Українська

## Requirements

- Linux, developed for Fedora
- DaVinci Resolve (free). The scripting functions it relies on were checked on 21.2.2
- Python 3, PySide6, FFmpeg with H.264 and H.265 decoders

## AppImage

Download the AppImage from the Releases page, then run `chmod +x Resolve_Media_Bridge-x86_64.AppImage` and start it. FFmpeg is not included, install it from RPM Fusion as described below.

## Install and run

On Fedora, enable [RPM Fusion](https://rpmfusion.org/Configuration), then:

```bash
sudo dnf swap ffmpeg-free ffmpeg --allowerasing
sudo dnf install python3-pyside6
git clone <repository-url>
cd resolve-media-bridge
python3 resolve_media_bridge.py
```

## Usage

1. Start the app. It installs its Lua script into Resolve's `Fusion/Scripts/Utility` folder.
2. In Resolve, open a project and run **Workspace → Scripts → Resolve Media Bridge**. Do this once after every Resolve start. Restart Resolve if the entry is missing.
3. In the app, choose a project and drop your files into the window.

If the chosen project is not open in Resolve, the file waits and is imported once you open it. The app never switches projects for you.

Converted files are stored in `~/Videos/Resolve Media Bridge`. Do not delete files that a project still uses.

## How it works

The free edition has no external scripting, so the app and a Lua script running inside Resolve exchange small text files in `~/.local/share/resolve-media-bridge/bridge`. The script only lists projects and imports media. It does not unlock any Studio feature. A future Resolve update may restrict Lua further and break the import.

## Limitations

- No cleanup of converted files yet
- No hardware-accelerated decoding, pause or packaged installer yet
- HDR footage is not tone-mapped; check the colours in Resolve
- The project list shows the current Project Manager folder only

## Testing

`tests/e2e.py` runs the real GUI and FFmpeg against a **mock** of Resolve. It needs PySide6, `lupa`, and FFmpeg with libx264 and libx265.

```bash
python3 tests/e2e.py
```

## Translating

Copy the `en` block in `translations.py`, translate the values and keep the `{placeholders}`.

---

This project is not affiliated with or endorsed by Blackmagic Design. DaVinci Resolve is their trademark.

## License

[MIT](LICENSE)
