#!/usr/bin/env python3
"""The 9:16 safe zones of the short-video apps, as numbers, as an overlay PNG, and laid over a frame sheet.

Usage:
  python3 safe-zones.py zones                     # the numbers per app and the band safe on all, as JSON
  python3 safe-zones.py overlay OUT.png           # a 1080x1920 transparent PNG: red where any app covers the frame
  python3 safe-zones.py check OUT_DIR FRAME.png…  # each frame with the overlay on top (needs ffmpeg), to look at

The overlay is red (half transparent) wherever at least one app puts its interface; what stays clear is the
band safe on all of them. Thin lines mark each app's own edge: TikTok cyan, YouTube yellow, Instagram magenta.
Each line sits just inside that app's safe edge, on top of the red.
A frame passes when no caption, number, badge, face or key word sits in the red.

Every number below was measured from the platform's own published safe-zone file or read from its own page,
on the date given. Apps change their layout: read the sources again before trusting a number older than about
six months, and update the table here. LinkedIn publishes no safe zone for 9:16 video (read 2026-12-09), so it
has no entry; use the band safe on all.

Standard library only; `check` calls ffmpeg.
"""
import json
import os
import shutil
import struct
import subprocess
import sys
import zlib

W, H = 1080, 1920
READ = "2026-12-09"

# Each zone: the rectangles the app's interface covers, as (x0, y0, x1, y1) in pixels at 1080x1920, end exclusive.
ZONES = {
    "tiktok": {
        "source": "https://ads.tiktok.com/help/article/video-ads-specifications (In-Feed standard safe zone file, "
                  "drawn at 720x1280, scaled x1.5)",
        "read": READ,
        "covered": {"top": 240, "bottom": 660, "left": 120, "right": 120,
                    "right_rail": "x >= 780 from y 840 down (the like, comment, share and profile buttons)"},
        "rects": [(0, 0, W, 240), (0, 1260, W, H), (0, 0, 120, H), (960, 0, W, H), (780, 840, W, H)],
    },
    "youtube": {
        "source": "https://services.google.com/fh/files/helpcenter/ytadsafezones.pdf (Universal Video Ad Safe Zones, "
                  "vertical overlay youtubesafezoneoverlay_vertical_final.png)",
        "read": READ,
        "covered": {"top": 288, "bottom": 672, "left": 48, "right": 192,
                    "right_rail": "the whole right 192 px, top to bottom"},
        "rects": [(0, 0, W, 288), (0, 1248, W, H), (0, 0, 48, H), (888, 0, W, H)],
    },
    "instagram": {
        "source": "https://www.facebook.com/business/ads-guide/update/video/instagram-reels "
                  "(14% top, 35% bottom, 6% each side)",
        "read": READ,
        "covered": {"top": 269, "bottom": 672, "left": 65, "right": 65,
                    "right_rail": "not given separately; inside the 35% bottom and 6% side",
                    "with_disclaimer": "Reels ads with a disclaimer: the bottom 40% (768 px), "
                                       "https://www.facebook.com/business/help/980593475366490"},
        "rects": [(0, 0, W, 269), (0, 1248, W, H), (0, 0, 65, H), (1015, 0, W, H)],
    },
}

# The band safe on all three: x 120..888, y 288..1248, less TikTok's rail (x >= 780 below y 840).
SAFE_ON_ALL = {
    "x": [120, 888], "y": [288, 1248],
    "except": "x 780..888 below y 840 (TikTok's right rail)",
    "captions": "x 120..780, y 840..1248: below the rail's top, left of the rail, above every bottom band",
}

LINE = {"tiktok": (0, 230, 255, 255), "youtube": (255, 214, 0, 255), "instagram": (255, 0, 200, 255)}
FILL = (230, 30, 30, 120)


def mask(rects):
    """1 where the rects cover the frame, row by row."""
    m = [bytearray(W) for _ in range(H)]
    for (x0, y0, x1, y1) in rects:
        for y in range(y0, y1):
            m[y][x0:x1] = b"\x01" * (x1 - x0)
    return m


def edge(m, x, y, r=3):
    """True for a safe pixel within r px of a covered one (the app's own outline)."""
    if m[y][x]:
        return False
    for yy in range(max(0, y - r), min(H, y + r + 1)):
        if 1 in m[yy][max(0, x - r):x + r + 1]:
            return True
    return False


def png(path, rows):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(r) for r in rows)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def overlay(path):
    union = mask([r for z in ZONES.values() for r in z["rects"]])
    own = {n: mask(z["rects"]) for n, z in ZONES.items()}
    rows = []
    for y in range(H):
        row = bytearray(W * 4)
        for x in range(W):
            px = FILL if union[y][x] else None
            for n in ("tiktok", "youtube", "instagram"):
                if edge(own[n], x, y):
                    px = LINE[n]
                    break
            if px:
                row[x * 4:x * 4 + 4] = bytes(px)
        rows.append(row)
    png(path, rows)


def check(out_dir, frames):
    ff = shutil.which("ffmpeg")
    if not ff:
        sys.exit("check needs ffmpeg on PATH")
    os.makedirs(out_dir, exist_ok=True)
    ov = os.path.join(out_dir, "safe-zones-overlay.png")
    if not os.path.exists(ov):
        overlay(ov)
    for f in frames:
        out = os.path.join(out_dir, os.path.splitext(os.path.basename(f))[0] + "-zones.png")
        subprocess.run([ff, "-v", "error", "-y", "-i", f, "-i", ov, "-filter_complex",
                        f"[0]scale={W}:{H}[b];[b][1]overlay", "-frames:v", "1", out], check=True)
        print(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["zones"]:
        print(json.dumps({"size": [W, H], "apps": {n: {k: v for k, v in z.items() if k != "rects"}
                                                   for n, z in ZONES.items()}, "safe_on_all": SAFE_ON_ALL}, indent=1))
    elif a[:1] == ["overlay"] and len(a) == 2:
        overlay(a[1])
    elif a[:1] == ["check"] and len(a) >= 3:
        check(a[1], a[2:])
    else:
        sys.exit(__doc__)
