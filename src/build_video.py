#!/usr/bin/env python3
"""Assemble video.mp4 from eight generated shot images plus the synth pad.

Video generation is unavailable for this account's region, so each shot is
a generated painterly image animated with a genuine camera move: the image
is upscaled 2x (anti-jitter), then ffmpeg zoompan applies a per-shot
push-in, pull-back or pan across 7.5 s at 30 fps, composited with a
procedural twinkling-star and drifting-dust overlay rendered by PIL.
Eight shots x 7.5 s = 60 s; every sheet sampling time (i+0.5)*60/8 sits
at the centre of a shot, 3.75 s from any cut. The original pad soundtrack
(synth_pad.py) is loudnormed to -14 LUFS and muxed as AAC.
Output: H.264 + AAC MP4, faststart.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SHOTS_DIR = os.path.join(ROOT, "assets", "shots")
FPS = 30
SEG = 7.5
FRAMES = int(FPS * SEG)

# Per-shot camera moves: (zoom_start, zoom_end, x_mode, y_mode).
# x/y modes: c = centred, l2r / r2l = pan across the overscan.
MOVES = [
    (1.00, 1.18, "c", "c"),      # 1 awakening: slow push-in on the mask
    (1.28, 1.00, "c", "c"),      # 2 sigil opens: pull back to the island
    (1.00, 1.22, "c", "c"),      # 3 moth born: push in to the staff
    (1.16, 1.16, "l2r", "c"),    # 4 star river flight: pan with her
    (1.00, 1.30, "c", "c"),      # 5 void storm: dramatic push-in
    (1.24, 1.00, "c", "c"),      # 6 staff planted: pull back over blooms
    (1.14, 1.04, "r2l", "c"),    # 7 full bloom: slow pan across plain
    (1.00, 1.12, "c", "c"),      # 8 return: gentle push-in at dawn
]


def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def probe_duration(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path], text=True)
    return float(out.strip())


def zoompan_expr(z0, z1, x_mode, y_mode):
    z = f"{z0}+({z1}-{z0})*on/{FRAMES}"
    if x_mode == "l2r":
        x = f"(iw-iw/zoom)*on/{FRAMES}"
    elif x_mode == "r2l":
        x = f"(iw-iw/zoom)*(1-on/{FRAMES})"
    else:
        x = "iw/2-(iw/zoom/2)"
    y = "ih/2-(ih/zoom/2)"
    return (f"scale=2160:3840:force_original_aspect_ratio=increase,"
            f"crop=2160:3840,"
            f"zoompan=z='{z}':x='{x}':y='{y}':d={FRAMES}:s=1080x1920:fps={FPS}")


def main(out="video.mp4"):
    tmp = os.path.join(ROOT, "tmp")
    os.makedirs(tmp, exist_ok=True)
    shots = [os.path.join(SHOTS_DIR, f"shot{i}.png") for i in range(1, 9)]
    for s in shots:
        if not os.path.exists(s):
            sys.exit(f"missing shot image: {s}")
    sparkle = os.path.join(tmp, "sparkle.mp4")
    run([sys.executable, os.path.join(HERE, "make_sparkle.py"), sparkle])
    normed = []
    for i, (shot, move) in enumerate(zip(shots, MOVES), 1):
        target = os.path.join(tmp, f"shot{i}.mp4")
        # Blend in RGB space: screen-blending YUV chroma planes shifts hue.
        fc = (f"[0:v]{zoompan_expr(*move)},format=gbrp[base];"
              f"[1:v]format=gbrp[sp];"
              f"[base][sp]blend=all_mode=screen:all_opacity=0.55,"
              f"format=yuv420p,eq=saturation=1.05[v]")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", shot,
             "-stream_loop", "-1", "-i", sparkle,
             "-filter_complex", fc, "-map", "[v]", "-t", str(SEG),
             "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
             target])
        print(f"shot{i}: {probe_duration(target):.3f}s")
        normed.append(target)
    listing = os.path.join(tmp, "concat.txt")
    with open(listing, "w") as f:
        for p in normed:
            f.write(f"file '{p}'\n")
    silent = os.path.join(tmp, "silent.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
         "-i", listing, "-c", "copy", silent])
    pad_wav = os.path.join(tmp, "pad.wav")
    run([sys.executable, os.path.join(HERE, "synth_pad.py"), pad_wav])
    out_path = out if os.path.isabs(out) else os.path.join(ROOT, out)
    run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", pad_wav,
         "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20",
         "-preset", "medium", "-pix_fmt", "yuv420p",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
         "-movflags", "+faststart", "-shortest", out_path])
    print(f"video {out_path}: {probe_duration(out_path):.3f}s, "
          f"{os.path.getsize(out_path)} bytes")
    run([sys.executable, os.path.join(HERE, "make_sheet.py"),
         out_path, os.path.join(ROOT, "keyframes.jpg")])


if __name__ == "__main__":
    main(*(sys.argv[1:2] or []))
