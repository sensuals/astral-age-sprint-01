#!/usr/bin/env python3
"""Astral Age Sprint entrypoint.

Copies the judged keyframe sheet (keyframes.jpg, eight stills extracted
from video.mp4 by the competition's exact ffmpeg commands) to the output
entry path and prints that path.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sheet = os.path.join(here, "keyframes.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = os.path.join(out_dir, "entry.png")
    shutil.copyfile(sheet, entry)
    print(entry)


if __name__ == "__main__":
    main()
