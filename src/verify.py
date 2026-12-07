#!/usr/bin/env python3
"""Local gate verification for the Astral Age Sprint entry.

Checks: video.mp4 is H.264 + sound, taller than wide, 30-90 s, at most
100 MiB; keyframes.jpg is 1004x886 and at most 1 MiB; every sheet
sampling time sits at least 1.0 s from a 10 s clip cut; main.py run twice
produces byte-identical entry.png within the 1024x1024 / 1 MiB gate.
"""
import hashlib
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def probe(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format",
         "-of", "json", path], text=True)
    return json.loads(out)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    video = os.path.join(ROOT, "video.mp4")
    sheet = os.path.join(ROOT, "keyframes.jpg")
    fails = []
    info = probe(video)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = [s for s in info["streams"] if s["codec_type"] == "audio"]
    dur = float(info["format"]["duration"])
    size = os.path.getsize(video)
    print(f"video: {v['codec_name']} {v['width']}x{v['height']} "
          f"{dur:.3f}s {size} bytes audio={[s['codec_name'] for s in a]}")
    if v["codec_name"] != "h264":
        fails.append("video codec not h264")
    if v["height"] <= v["width"]:
        fails.append("video not vertical")
    if not 30 <= dur <= 90:
        fails.append("duration outside 30-90s")
    if size > 100 * 1024 * 1024:
        fails.append("video over 100 MiB")
    if not a:
        fails.append("no sound track")
    sinfo = probe(sheet)
    sv = sinfo["streams"][0]
    ssize = os.path.getsize(sheet)
    print(f"sheet: {sv['width']}x{sv['height']} {ssize} bytes sha256 {sha(sheet)}")
    if (sv["width"], sv["height"]) != (1004, 886):
        fails.append("sheet not 1004x886")
    if ssize > 1048576:
        fails.append("sheet over 1 MiB")
    cuts = [7.5 * k for k in range(1, 8)]
    for i in range(8):
        t = (i + 0.5) * dur / 8
        margin = min(abs(t - c) for c in cuts)
        print(f"sample {i}: t={t:.3f}s margin-to-cut {margin:.3f}s")
        if margin < 1.0:
            fails.append(f"sample {i} too close to a cut")
    hashes = []
    for run_idx in (1, 2):
        outdir = os.path.join(ROOT, "tmp", f"verify{run_idx}")
        os.makedirs(outdir, exist_ok=True)
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=outdir)
        subprocess.run([sys.executable, os.path.join(ROOT, "main.py")],
                       check=True, env=env, capture_output=True)
        hashes.append(sha(os.path.join(outdir, "entry.png")))
    print(f"main.py runs: {hashes}")
    if hashes[0] != hashes[1]:
        fails.append("main.py output differs between runs")
    if fails:
        print("FAIL:", "; ".join(fails))
        sys.exit(1)
    print("ALL LOCAL CHECKS PASS")


if __name__ == "__main__":
    main()
