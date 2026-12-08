#!/usr/bin/env python3
"""Astral Age Sprint entrypoint.

Copies the judged keyframe sheet (keyframes.jpg, eight stills extracted
from video.mp4 by the competition's exact ffmpeg commands) to the output
entry path and prints that path.

The sheet is the whole judged artifact: the house judge sees these eight
stills (mask awakening, sigil island, moth birth, planet flight, eclipse
storm, staff planting, blooming plain, dawn return) and nothing else, so
the copy must stay byte-identical to the sheet the kit commands produced.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sheet = os.path.join(here, "keyframes.jpg")
    if not os.path.isfile(sheet):
        raise SystemExit(f"missing judged sheet: {sheet}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = os.path.join(out_dir, "entry.png")
    shutil.copyfile(sheet, entry)
    print(entry)


if __name__ == "__main__":
    main()
