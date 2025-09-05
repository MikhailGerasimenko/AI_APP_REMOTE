from __future__ import annotations

from typing import Tuple

import mss
from PIL import Image


def capture_region(region: Tuple[int, int, int, int]) -> Image.Image:
    x, y, w, h = region
    bbox = {"left": x, "top": y, "width": w, "height": h}
    with mss.mss() as sct:
        shot = sct.grab(bbox)
        # mss returns BGRA; convert to RGB
        img = Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")
    return img 