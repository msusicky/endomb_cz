# -*- coding: utf-8 -*-
"""Create a static map image for the ambulance location."""

from __future__ import annotations

import math
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw

LAT = 50.422255
LON = 14.909401
ZOOM = 16
WIDTH = 550
HEIGHT = 425
OUT = Path(__file__).resolve().parent / "images" / "mapa.png"


def deg2num(lat: float, lon: float, zoom: int) -> tuple[float, float]:
    n = 2.0**zoom
    x = (lon + 180.0) / 360.0 * n
    lat_rad = math.radians(lat)
    y = (1.0 - math.log(math.tan(lat_rad) + 1.0 / math.cos(lat_rad)) / math.pi) / 2.0 * n
    return x, y


def fetch_tile(z: int, x: int, y: int) -> Image.Image:
    url = f"https://tile.openstreetmap.org/{z}/{x}/{y}.png"
    req = urllib.request.Request(url, headers={"User-Agent": "endomb.cz-static-copy/1.0"})
    with urllib.request.urlopen(req, timeout=30) as response:
        return Image.open(BytesIO(response.read())).convert("RGB")


def main() -> None:
    x, y = deg2num(LAT, LON, ZOOM)
    center_px = x * 256
    center_py = y * 256
    left = int(center_px - WIDTH / 2)
    top = int(center_py - HEIGHT / 2)
    right = left + WIDTH
    bottom = top + HEIGHT

    tile_x0 = left // 256
    tile_y0 = top // 256
    tile_x1 = (right - 1) // 256
    tile_y1 = (bottom - 1) // 256

    canvas = Image.new(
        "RGB",
        ((tile_x1 - tile_x0 + 1) * 256, (tile_y1 - tile_y0 + 1) * 256),
        (220, 220, 220),
    )
    for ty in range(tile_y0, tile_y1 + 1):
        for tx in range(tile_x0, tile_x1 + 1):
            tile = fetch_tile(ZOOM, tx, ty)
            canvas.paste(tile, ((tx - tile_x0) * 256, (ty - tile_y0) * 256))

    crop = canvas.crop((left - tile_x0 * 256, top - tile_y0 * 256, right - tile_x0 * 256, bottom - tile_y0 * 256))
    draw = ImageDraw.Draw(crop)
    mx, my = WIDTH // 2, HEIGHT // 2
    draw.ellipse((mx - 8, my - 8, mx + 8, my + 8), fill=(200, 40, 40), outline=(120, 20, 20))
    crop.save(OUT)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
