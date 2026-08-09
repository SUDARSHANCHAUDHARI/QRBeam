<h1 align="center">QRBeam</h1>

<p align="center">Turns the clipboard URL (or an argument) into a QR code you can scan to open a build/link on a real device</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Turns the clipboard URL (or an argument) into a QR code you can scan to open a build/link on a real device. Saves a PNG and opens it. Requires `qrcode` (pip install "qrcode[pil]").

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="QRBeam screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/QRBeam.git
cd QRBeam
```

## Usage

```bash
python3 qr_beam.py                # QR from clipboard
python3 qr_beam.py "https://…"    # QR from argument
python3 qr_beam.py --about
```

## Requirements

- qrcode — `python3 -m pip install --user "qrcode[pil]"`

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**QRBeam** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
