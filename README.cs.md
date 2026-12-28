# Resolve Media Bridge

[English](README.md) · Čeština

DaVinci Resolve Free na Linuxu neumí dekódovat H.264, H.265 ani AAC. Resolve Media Bridge převede videa do DNxHR se zvukem PCM a naimportuje je do projektu, který vybereš.

![Snímek obrazovky](docs/screenshot.png)

## Co umí

- Přetáhneš videa, vybereš projekt a je hotovo
- DNxHR LB (výchozí), SQ, HQ a HQX 10bit
- Proměnnou snímkovou frekvenci převede na konstantní a zachová všechny zvukové stopy
- Jeden převedený soubor sdílí více projektů
- Průběh, rychlost, zbývající čas a kontrola volného místa
- Originály nikdy neupravuje
- 8 jazyků: angličtina, čeština, slovenština, němčina, polština, španělština, francouzština, ukrajinština

## Požadavky

- Linux, vyvíjeno pro Fedoru
- DaVinci Resolve (Free). Potřebné skriptovací funkce jsou ověřené na verzi 21.2.2
- Python 3, PySide6, FFmpeg s dekodéry H.264 a H.265

## Instalace a spuštění

Na Fedoře nejdřív zapni [RPM Fusion](https://rpmfusion.org/Configuration), potom:

```bash
sudo dnf swap ffmpeg-free ffmpeg --allowerasing
sudo dnf install python3-pyside6
git clone <adresa-repozitare>
cd resolve-media-bridge
python3 resolve_media_bridge.py
```

## Použití

1. Spusť aplikaci. Sama nainstaluje Lua skript do složky `Fusion/Scripts/Utility`.
2. V Resolve otevři projekt a spusť **Workspace → Scripts → Resolve Media Bridge**. Stačí jednou po každém startu Resolve. Pokud položka chybí, Resolve restartuj.
3. V aplikaci vyber projekt a přetáhni do okna videa.

Pokud vybraný projekt není v Resolve otevřený, soubor počká a naimportuje se po jeho otevření. Aplikace projekty sama nepřepíná.

Převedené soubory jsou v `~/Videos/Resolve Media Bridge`. Nemaž ty, které nějaký projekt používá.

## Jak to funguje

Free verze nemá externí skriptování, proto si aplikace a Lua skript uvnitř Resolve vyměňují malé textové soubory v `~/.local/share/resolve-media-bridge/bridge`. Skript pouze vypisuje projekty a importuje média. Neodemyká žádnou funkci verze Studio. Budoucí aktualizace Resolve může Lua dál omezit a import tím přestane fungovat.

## Omezení

- Zatím chybí úklid převedených souborů
- Zatím chybí hardwarové dekódování, pozastavení a instalační balíček
- HDR záběry se nepřevádějí do SDR, zkontroluj barvy v Resolve
- Seznam projektů ukazuje jen aktuální složku Project Manageru

## Testy

`tests/e2e.py` spouští skutečné GUI a FFmpeg proti **napodobenině** Resolve. Potřebuje PySide6, `lupa` a FFmpeg s libx264 a libx265.

```bash
python3 tests/e2e.py
```

---

Projekt není spojený se společností Blackmagic Design ani jí podporovaný. DaVinci Resolve je její ochranná známka.

## Licence

[MIT](LICENSE)
