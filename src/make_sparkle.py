#!/usr/bin/env python3
"""Procedural twinkling-star and drifting-dust overlay (black background).

Rendered with PIL at 1080x1920, 30 fps, 7.5 s, then screen-blended over
each shot in build_video.py so the painted scenes shimmer and drift like
living airbrush art. Fixed seed: the overlay is reproducible from source.
"""
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

W, H, FPS, DUR = 1080, 1920, 30, 7.5
FRAMES = int(FPS * DUR)


def main(out="sparkle.mp4"):
    rng = np.random.default_rng(20261207)
    stars = []
    for _ in range(140):
        stars.append((rng.uniform(0, W), rng.uniform(0, H),
                      rng.uniform(0.6, 2.2), rng.uniform(0, 2 * math.pi),
                      rng.uniform(0.5, 1.6)))
    dust = []
    for _ in range(90):
        dust.append((rng.uniform(0, W), rng.uniform(0, H),
                     rng.uniform(1.5, 4.5), rng.uniform(-14, 14),
                     rng.uniform(-26, -8), rng.uniform(0, 2 * math.pi)))
    tmpdir = os.path.join(os.path.dirname(os.path.abspath(out)), "sparkle-frames")
    os.makedirs(tmpdir, exist_ok=True)
    for f in range(FRAMES):
        t = f / FPS
        img = Image.new("RGB", (W, H), (0, 0, 0))
        d = ImageDraw.Draw(img)
        for x, y, r, ph, sp in stars:
            tw = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(ph + t * sp * 2 * math.pi))
            v = int(255 * tw)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(v, int(v * 0.92), int(v * 0.7)))
            if tw > 0.85:
                L = r * 5
                d.line([x - L, y, x + L, y], fill=(v, v, int(v * 0.8)), width=1)
                d.line([x, y - L, x, y + L], fill=(v, v, int(v * 0.8)), width=1)
        for x, y, r, vx, vy, ph in dust:
            dx = (x + vx * t + 8 * math.sin(ph + t)) % W
            dy = (y + vy * t) % H
            v = int(120 + 80 * math.sin(ph + t * 1.7))
            d.ellipse([dx - r, dy - r, dx + r, dy + r],
                      fill=(v, int(v * 0.85), int(v * 0.55)))
        img.save(os.path.join(tmpdir, f"f{f:04d}.png"))
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS),
         "-i", os.path.join(tmpdir, "f%04d.png"),
         "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out],
        check=True)
    print(f"wrote {out}: {FRAMES} frames")


if __name__ == "__main__":
    main(*(sys.argv[1:2] or []))
