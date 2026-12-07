#!/usr/bin/env python3
"""Regenerate the registry QR code.

    pip install segno
    python3 qr.py https://amittbhardwj.github.io/baby-registry/

Writes qr.png (370 px, error correction Q, warm near-black on white). Resize to
the invitation box (99 px worked) with Pillow/Preview, then re-check it scans.
"""
import sys

import segno

url = sys.argv[1] if len(sys.argv) > 1 else "https://amittbhardwj.github.io/baby-registry/"
segno.make(url, error="q", micro=False).save(
    "qr.png", scale=10, border=2, dark="#3A2E2B", light="#FFFFFF"
)
print(f"qr.png written for {url}")
