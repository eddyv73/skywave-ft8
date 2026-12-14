<div align="center">

# 📡 Skywave FT8

**A modern, dark, single-window face for WSJT-X — live world map, flags and beginner helpers for your first FT8 contacts.**

[![Latest release](https://img.shields.io/github/v/release/eddyv73/skywave-ft8?style=flat-square&color=F0B429)](https://github.com/eddyv73/skywave-ft8/releases/latest)
[![Based on WSJT-X 3.0.1](https://img.shields.io/badge/based%20on-WSJT--X%203.0.1-2F81F7?style=flat-square)](https://wsjt.sourceforge.io/wsjtx.html)
[![Platform](https://img.shields.io/badge/platform-macOS%20(Apple%20Silicon)-7DA6FF?style=flat-square)](#build-on-macos)
[![Qt 5](https://img.shields.io/badge/Qt-5-41CD52?style=flat-square)](https://www.qt.io)
[![License: GPL v3](https://img.shields.io/badge/license-GPL%20v3-17C964?style=flat-square)](COPYING)

[Download](#download) · [Features](#features) · [Tour](#tour) · [Build](#build-on-macos) · [Quick start](#quick-start) · [Credits](#credits-and-license) · [Español](README.es.md)

</div>

![Skywave FT8 main window](docs/screenshots/hero.png)

**Skywave FT8** is an **unofficial** fork of [WSJT-X](https://wsjt.sourceforge.io/wsjtx.html) 3.0.1
that rebuilds the interface around one idea: you should *see* the band. Everything lives in a
single dark window with dockable panels — a decode table with flags and distances, a live map
with the grey line, a big "will I transmit?" sign and the waterfall — while the decoder, the
transmitter and rig control are untouched WSJT-X. The interface is in Spanish.

> ⚠️ **Skywave FT8 is not the official WSJT-X and is not affiliated with the WSJT team.**
> The FT8 decoder, transmission and CAT control are WSJT-X's, unchanged. Only the interface
> changes. For the official program, go to <https://wsjt.sourceforge.io>.

## Download

**[⬇ Download the latest installer](https://github.com/eddyv73/skywave-ft8/releases/latest)** — macOS 15 or newer, Apple Silicon (M1/M2/M3/M4…).

1. Download `Skywave-FT8-…-macOS-arm64.pkg` and double-click it.
2. The installer isn't notarized by Apple, so macOS will refuse it the first time. Open
   **System Settings → Privacy & Security**, scroll down, click **Open Anyway** and run it again.
3. Open **Skywave FT8** from Applications.

Skywave FT8 keeps its own settings (profile "Skywave"), so it never touches an official WSJT-X
installed on the same Mac. Every release is built by [GitHub Actions](.github/workflows/skywave-release.yml)
straight from this repository.

## Features

- 🪟 **One window, dockable panels** — header dashboard, band activity, transmission, live map,
  waterfall and "My QSO". Drag a panel title to float it; double-click to dock it back. The
  layout is saved on exit.
- 📋 **Band activity table** — UTC, signal bar, DT, Hz, station with flag, message, country and
  distance. Double-click to answer; right-click to answer, copy the call or message, or look
  it up on QRZ.com. Each 15 s cycle is separated so you can read it at a glance.
- 🗺 **Live map** — four projections: **station-centred** azimuthal (true bearing and distance),
  **flat** (Miller cylindrical), **conic** and a **3D globe** you spin by dragging. Stations pulse
  in, fade with age, are coloured by band and sized by signal; CQ callers get a white ring.
- 🌗 **Grey line** — night shadow and the golden dusk/dawn band, updated every minute.
- 🎯 **"Who should I answer?"** — the stations calling CQ right now, ranked by your chance of a
  contact (strong and nobody answering them first).
- 📶 **Band meter** — open, fair, weak or closed, from what you heard in the last 15 minutes.
- 🔴 **Armed / On air sign** — a big banner that says whether the next cycle **will transmit**
  (NOT ARMED · STANDBY · ARMED · ON AIR), with a one-click **Disarm**.
- 🔔 **macOS notifications** — when a new country shows up or someone answers you.
- 👂 **"Who hears me?"** — PSK Reporter spots of your signal drawn on the map (read-only query,
  it never publishes anything).
- 🌊 **Waterfall** with a new dark "XE" palette. The classic WSJT-X controls are still one
  click away in their own panel.

## Tour

**Band activity — every decode with flag, country and distance.** Signal bars go from red to
green; `~` marks a distance estimated from the prefix when no grid was sent.

![Band activity](docs/screenshots/activity.png)

**Live map — where the band is open, right now.** Grey line, band meter and the
"Who should I answer?" list. Here, 40 m at night: Japan, Australia and New Zealand.

![Live map](docs/screenshots/map.png)

**Transmission — bands, the armed sign and your messages.** One button per band; the sign tells
you plainly whether you are about to go on air.

<p align="center"><img src="docs/screenshots/transmit.png" alt="Transmission panel" width="300"></p>

**Waterfall and My QSO — what you send and what comes back on your RX frequency.**

![Waterfall and My QSO](docs/screenshots/waterfall.png)

## Build on macOS

Tested on macOS 15+ (Apple Silicon) with Homebrew.

```sh
brew install qt@5 boost gcc fftw libusb cmake autoconf automake libtool pkg-config

# Hamlib 4.7.1, built separately
git clone --depth 1 --branch 4.7.1 https://github.com/Hamlib/Hamlib.git hamlib-src
cd hamlib-src && ./bootstrap && ./configure --prefix="$PWD/../hamlib-prefix" \
  --disable-shared --enable-static --without-cxx-binding
make -j"$(sysctl -n hw.ncpu)" && make install && cd ..

# Skywave FT8
git clone https://github.com/eddyv73/skywave-ft8.git
cmake -S skywave-ft8 -B build -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_OSX_DEPLOYMENT_TARGET=14.0 \
  -DCMAKE_Fortran_COMPILER="$(brew --prefix gcc)/bin/gfortran" \
  -DCMAKE_PREFIX_PATH="$PWD/hamlib-prefix;$(brew --prefix qt@5);$(brew --prefix libusb);$(brew --prefix fftw);$(brew --prefix boost)"
cmake --build build -j"$(sysctl -n hw.ncpu)"
cmake --install build --prefix instalado
codesign --force --deep -s - instalado/wsjtx.app
```

- `CMAKE_OSX_DEPLOYMENT_TARGET=14.0` is required: the original value (10.12) no longer builds
  with the current libc++.
- `cmake --install` may print `fixup_bundle` errors; the app works anyway.
- That build uses the Homebrew libraries on your Mac. To make a self-contained app like the
  released one, follow the steps in [the release workflow](.github/workflows/skywave-release.yml)
  (`macdeployqt` plus [Darwin/bundle_deps.py](Darwin/bundle_deps.py)).

## Quick start

1. [Download](#download) the installer, or build it yourself (above).
2. Open **Skywave FT8** and set your callsign, grid, radio and sound card in Settings, as in
   WSJT-X. It uses its own profile ("Skywave"); to run another one side by side, start it with
   `open -n "/Applications/Skywave FT8.app" --args --rig-name=OTHER`.
3. Pick a band with the band buttons and press **Monitor**. Decodes appear in the table and
   on the map within one 15 s cycle.
4. To answer someone, double-click their line. Watch the sign: nothing is sent until it reads
   **ARMED**.

> Skywave FT8 transmits exactly like WSJT-X. Make sure your antenna is tuned and your licence
> allows the band before enabling Tx.

## Project layout

Skywave FT8 keeps the WSJT-X source tree as is; the new interface lives in a few widgets:

```
.
├── widgets/
│   ├── XeHeader.*           # dashboard header: frequency, band, cycle bar, state
│   ├── XeDecodeTable.*      # band activity table with flags, country and distance
│   ├── MapWindow.*          # live map, projections, grey line, "who should I answer?"
│   └── mainwindow.*         # single window with dockable panels, armed sign
├── contrib/QDarkStyleSheet/ # dark theme
├── docs/screenshots/        # README images
└── README-WSJT-X.md         # the original WSJT-X README
```

To see every change against the original code:

```sh
git diff upstream-3.0.1 HEAD
```

## Roadmap

Ideas to continue (contributions welcome):

- A notarized installer, and builds for Intel Macs, Linux and Windows.
- English interface (translations).
- Logbook view with worked countries on the map.

## Credits and license

WSJT-X is the work of Joe Taylor, K1JT, Steve Franke, K9AN, Bill Somerville, G4WJS, and the
WSJT development team. See [README-WSJT-X.md](README-WSJT-X.md) and [AUTHORS](AUTHORS).

Skywave FT8 is distributed under the same license, **GNU GPL v3** (see [COPYING](COPYING)).
The git history starts with the unmodified WSJT-X 3.0.1 code (tag `upstream-3.0.1`).
Continent outlines on the map are public domain (Natural Earth).
