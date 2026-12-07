#!/usr/bin/env python3
"""Build keyframes.jpg from video.mp4 with the competition's exact commands.

Runs the ffprobe/ffmpeg/awk commands from competition.yaml verbatim:
8 stills at (i+0.5)*duration/8, each fitted into 248x441 on black, tiled
4x2 with padding 4 at -q:v 3 (1004x886). If the JPEG exceeds 1 MiB the
tile command is repeated with -q:v 8, as the kit instructs. The still
PNGs are removed afterwards; the sheet itself is never edited.
"""
import os
import subprocess
import sys


def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main(video="video.mp4", sheet="keyframes.jpg"):
    workdir = os.path.dirname(os.path.abspath(video)) or "."
    name = os.path.basename(video)
    d = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", name], cwd=workdir, text=True).strip()
    print(f"duration {d}")
    for i in range(8):
        t = subprocess.check_output(
            ["awk", "-v", f"i={i}", "-v", f"d={d}",
             "BEGIN { printf \"%.3f\", (i + 0.5) * d / 8 }"], text=True).strip()
        run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", name,
             "-frames:v", "1", "-vf",
             "scale=248:441:force_original_aspect_ratio=decrease,"
             "pad=248:441:(ow-iw)/2:(oh-ih)/2:black",
             f"still-{i}.png"])
    sheet_name = os.path.basename(sheet)
    run(["ffmpeg", "-v", "error", "-y", "-i", "still-%d.png", "-vf",
         "tile=4x2:padding=4:color=black", "-frames:v", "1", "-q:v", "3",
         sheet_name])
    path = os.path.join(workdir, sheet_name)
    size = os.path.getsize(path)
    if size > 1048576:
        print(f"sheet {size} bytes over 1 MiB, repeating tile at -q:v 8")
        run(["ffmpeg", "-v", "error", "-y", "-i", "still-%d.png", "-vf",
             "tile=4x2:padding=4:color=black", "-frames:v", "1", "-q:v", "8",
             sheet_name])
        size = os.path.getsize(path)
    for i in range(8):
        os.remove(os.path.join(workdir, f"still-{i}.png"))
    print(f"sheet {path}: {size} bytes")


if __name__ == "__main__":
    main(*(sys.argv[1:3] or []))
