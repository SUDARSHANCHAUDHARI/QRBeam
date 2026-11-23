#!/usr/bin/env python3
"""
qr_beam.py — QRBeam (SudarshanTechLabs)   [UNVERIFIED — needs `qrcode`]

Turns the clipboard URL (or an argument) into a QR code you can scan to open a build/link
on a real device. Saves a PNG and opens it. Requires `qrcode` (pip install "qrcode[pil]").

Usage:
  python3 qr_beam.py                # QR from clipboard
  python3 qr_beam.py "https://…"    # QR from argument
  python3 qr_beam.py --about
"""
import sys
import subprocess
from pathlib import Path
from datetime import datetime

OUT = Path.home() / "Documents" / "QRBeam"
ABOUT = ("\n  QRBeam v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def clipboard() -> str:
    try:
        return subprocess.run(["pbpaste"], capture_output=True, text=True, timeout=5).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    text = sys.argv[1] if len(sys.argv) > 1 else clipboard()
    if not text:
        print("nothing to encode (clipboard empty)"); sys.exit(1)
    try:
        import qrcode
    except ImportError:
        print('QRBeam needs the qrcode library:  python3 -m pip install --user "qrcode[pil]"')
        sys.exit(1)
    looks_like_url = text.startswith(("http://", "https://"))
    if not looks_like_url:
        print("  ! not a URL: the PNG keeps this text in plain form", file=sys.stderr)
    try:
        img = qrcode.make(text)
    except qrcode.exceptions.DataOverflowError:
        print(f"too long for a QR code ({len(text.encode())} bytes)", file=sys.stderr); sys.exit(1)
    OUT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime('%Y%m%d-%H%M%S')
    dest = OUT / f"qr-{stamp}.png"
    n = 1
    while dest.exists():
        n += 1
        dest = OUT / f"qr-{stamp}-{n}.png"
    img.save(dest)
    print(f"  ✓ {dest}  ({text[:60] if looks_like_url else f'{len(text)} chars'})")
    subprocess.run(["open", str(dest)], check=False)


if __name__ == "__main__":
    main()
