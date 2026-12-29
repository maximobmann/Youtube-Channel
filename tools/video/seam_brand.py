"""One atomic on-screen channel mark. Pixel coordinates are for the icon's centreline."""
from __future__ import annotations

import argparse
import hashlib
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import ImageFont

ASSETS = Path(__file__).resolve().parents[2] / "brand"
AVATAR = ASSETS / "seam-profile.jpg"
FONT = ASSETS / "Outfit.ttf"
AVATAR_SHA256 = "40f372e700214801da83f66fe34d2101d44dcf281eb8279d4266991324c202bc"


def verify_assets():
    for path, digest in ((AVATAR, AVATAR_SHA256),
                         (FONT, "fc7287273e66929776e2ba54f144fe699080bec29f61bf649d70d871468aeade")):
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Missing or changed channel asset: {path.name}. Check the brand guide.")


@lru_cache(maxsize=12)
def lockup(diameter=108, ink="F0ECE2"):
    """Return read-only straight-alpha BGRA. The icon and type occupy one layer."""
    verify_assets()
    if not 24 <= diameter <= 1200:
        raise ValueError("Choose a diameter in the range 24–1200")
    colour = tuple(bytes.fromhex(ink)[::-1])
    if len(colour) != 3:
        raise ValueError("Use a six-digit RGB hex colour")
    scale = 4
    n = diameter * scale
    face = ImageFont.truetype(str(FONT), round(n * 1.13))
    face.set_variation_by_axes([650])
    mask = face.getmask("seam", mode="L")
    pixels = np.asarray(mask, dtype=np.uint8).reshape(mask.size[::-1])
    x, y, w, h = cv2.boundingRect(pixels)
    pixels = pixels[y:y+h, x:x+w]
    w, h = round(w / scale), round(h / scale)
    start = diameter + round(diameter * 0.22)
    top = (diameter - h) // 2
    mark = np.zeros((diameter, start + w, 4), dtype=np.uint8)
    avatar = cv2.imread(str(AVATAR), cv2.IMREAD_COLOR)
    if avatar is None or avatar.shape[:2] != (800, 800):
        raise ValueError("Expected the 800 px square channel profile photo")
    mark[:, :diameter, :3] = cv2.resize(avatar, (diameter, diameter), interpolation=cv2.INTER_AREA)
    mask = np.zeros((n, n), dtype=np.uint8)
    cv2.circle(mask, (n-1, n-1), n-1, 255, -1, cv2.LINE_AA, shift=1)
    mark[:, :diameter, 3] = cv2.resize(mask, (diameter, diameter), interpolation=cv2.INTER_AREA)
    mark[:, start:, :3] = colour
    mark[top:top+h, start:, 3] = cv2.resize(pixels, (w, h), interpolation=cv2.INTER_AREA)
    mark.flags.writeable = False
    return mark


def place(frame, x, cy, diameter=108, opacity=1.0, *, center=False, ink="F0ECE2"):
    """Composite onto a BGR video frame. x is the left edge or the centre of the pair."""
    mark = lockup(diameter, ink)
    h, w = mark.shape[:2]
    x = round(x - (w / 2 if center else 0))
    y = round(cy - h / 2)
    if x < 0 or y < 0 or x + w > frame.shape[1] or y + h > frame.shape[0]:
        raise ValueError("The entire profile icon and wordmark must be in frame")
    area = frame[y:y+h, x:x+w]
    a = mark[:, :, 3:].astype(np.float32) * (np.clip(opacity, 0, 1) / 255.0)
    area[:] = np.rint(area * (1 - a) + mark[:, :, :3] * a).astype(np.uint8)
    return x, y, w, h


def main():
    p = argparse.ArgumentParser(description="Export the combined profile icon and channel name for a video editor.")
    p.add_argument("output", type=Path)
    p.add_argument("--diameter", type=int, default=360)
    p.add_argument("--ink", default="F0ECE2", help="Wordmark colour on a dark background. Try 090E13 for light scenes.")
    a = p.parse_args()
    if a.output.suffix.lower() != ".png":
        p.error("Choose a transparent .png output")
    layer = lockup(a.diameter, a.ink)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    ok, buf = cv2.imencode(".png", layer)
    if not ok:
        raise RuntimeError("PNG encoding failed")
    with a.output.open("xb") as f:
        f.write(buf.tobytes())
    print(f"{a.output}   {layer.shape[1]} × {layer.shape[0]}   RGBA")


if __name__ == "__main__":
    main()
