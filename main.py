#!/usr/bin/env python3
"""Astral Age Sprint entrypoint.

Copies the judged keyframe sheet (keyframes.jpg, eight stills extracted
from video.mp4 by the competition's exact ffmpeg commands) to the output
entry path and prints that path.

The sheet is the whole judged artifact: the house judge sees these eight
stills and nothing else, so the copy must stay byte-identical to the
sheet the kit commands produced. In time order: (1) the chrome mask
wakes with star eyes, (2) Vespera lifts the mask and reveals her face,
(3) the star-moth is born from the crystal, (4) she rides a chrome
star-sled over the neon grid toward the crystal cathedral, (5) the
eclipse stag looms and the moth shields her, (6) the moth becomes a
winged sprite at the aurora pool, (7) the moth bursts into a golden
phoenix over the blooming plain, (8) at dawn she holds the mask, the
sprite on her shoulder.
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
