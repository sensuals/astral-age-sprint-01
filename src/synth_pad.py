#!/usr/bin/env python3
"""Original generative synth-pad soundtrack for Astral Age Sprint.

Six 10-second segments follow the six video shots. Each segment holds a
detuned analog-style pad chord (two oscillators per note, +/-6 cents) with
slow attack/release, a soft feedback echo, and a sparse pluck motif that
returns in the final segment so the ending musically rhymes with the opening.
Everything is synthesised from sine partials with numpy; no samples.
"""
import math
import wave

import numpy as np

SR = 48000
SEG = 7.5
SEGMENTS = 8
DUR = SEG * SEGMENTS

# Chord voicings per segment (Hz), warm 80s New Age extensions.
A2, E3, A3, C4, E4, G4, B4 = 110.0, 164.81, 220.0, 261.63, 329.63, 392.0, 493.88
F2, C3, F3, A3b, C4b, E4b, G4b = 87.31, 130.81, 174.61, 220.0, 261.63, 329.63, 392.0
C3c, G3, C4c, E4c, G4c, B4c, D5 = 130.81, 196.0, 261.63, 329.63, 392.0, 493.88, 587.33
G2, D3, G3b, B3, D4, E4d, A4 = 98.0, 146.83, 196.0, 246.94, 293.66, 329.63, 440.0
CHORDS = [
    [A2, E3, A3, C4, E4, G4],          # Am9 - awakening
    [F2, C3, F3, A3b, C4b, E4b],       # Fmaj9 - sigil opens
    [A2, E3, A3, C4, E4, B4],          # Am9 - moth is born
    [C3c, G3, C4c, E4c, G4c, D5],      # Cmaj9 - star river flight
    [G2, D3, G3b, B3, D4, A4],         # G6/9 - void storm tension
    [F2, C3, F3, A3b, C4b, G4b],       # Fmaj9add - staff planted
    [C3c, G3, C4c, E4c, G4c, B4c],     # Cmaj9 - full bloom
    [A2, E3, A3, C4, E4, B4],          # Am9 - return at dawn
]
# Pluck motif (A minor pentatonic-ish), played at segment starts 1, 3 and 6.
MOTIF = [440.0, 523.25, 659.25, 783.99, 659.25]


def adsr(n, attack=2.2, release=2.5):
    t = np.arange(n) / SR
    env = np.ones(n)
    a = int(attack * SR)
    r = int(release * SR)
    env[:a] = 0.5 - 0.5 * np.cos(np.pi * np.arange(a) / a)
    env[-r:] = 0.5 + 0.5 * np.cos(np.pi * np.arange(r) / r)
    # gentle breathing LFO so the pad never sits perfectly still
    env *= 1.0 + 0.06 * np.sin(2 * np.pi * 0.07 * t)
    return env


def pad_chord(freqs, n, seed):
    rng = np.random.default_rng(seed)
    out = np.zeros(n)
    t = np.arange(n) / SR
    for f in freqs:
        for detune_cents in (-6.0, 6.0):
            fd = f * (2.0 ** (detune_cents / 1200.0))
            phase = rng.uniform(0, 2 * math.pi)
            out += np.sin(2 * np.pi * fd * t + phase)
            out += 0.35 * np.sin(2 * np.pi * fd * 2 * t + phase)
            out += 0.12 * np.sin(2 * np.pi * fd * 3 * t + phase)
    return out / (len(freqs) * 2)


def pluck(freq, start_s, total):
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    env = np.exp(-t * 3.2) * (1 - np.exp(-t * 90))
    tone = (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 2 * t)) * env
    s = int(start_s * SR)
    end = min(total, s + n)
    return s, tone[: end - s]


def main(out_path="pad.wav"):
    total = int(DUR * SR)
    left = np.zeros(total)
    right = np.zeros(total)
    seg_n = int(SEG * SR)
    for i, chord in enumerate(CHORDS):
        seg = pad_chord(chord, seg_n, seed=100 + i) * adsr(seg_n)
        # slight stereo spread: right channel delayed 11 ms
        delay = int(0.011 * SR)
        s = i * seg_n
        left[s : s + seg_n] += seg * 0.9
        rs = min(total, s + delay)
        right[rs : rs + seg_n] += seg[: total - rs] * 0.9
    # motif at segments 0, 2, 7 (awakening, moth born, return)
    for seg_idx in (0, 2, 7):
        base = seg_idx * SEG + 0.8
        for j, f in enumerate(MOTIF):
            s, tone = pluck(f, base + j * 0.55, total)
            left[s : s + len(tone)] += tone * 0.22
            right[s : s + len(tone)] += tone * 0.22
    # feedback echo, 0.38 s, soft
    d = int(0.38 * SR)
    for ch in (left, right):
        echo = np.zeros(total)
        echo[d:] = ch[:-d] * 0.32
        echo[2 * d :] += ch[: -2 * d] * 0.14
        ch += echo
    # global fade in/out
    fade = int(1.5 * SR)
    ramp = np.linspace(0, 1, fade)
    left[:fade] *= ramp
    right[:fade] *= ramp
    left[-fade:] *= ramp[::-1]
    right[-fade:] *= ramp[::-1]
    peak = max(np.max(np.abs(left)), np.max(np.abs(right)), 1e-9)
    scale = 0.72 / peak
    inter = np.empty(total * 2, dtype=np.int16)
    inter[0::2] = np.clip(left * scale, -1, 1) * 32767
    inter[1::2] = np.clip(right * scale, -1, 1) * 32767
    with wave.open(out_path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(inter.tobytes())
    print(f"wrote {out_path}: {DUR:.0f}s stereo {SR}Hz peak-scaled {scale:.3f}")


if __name__ == "__main__":
    import sys

    main(sys.argv[1] if len(sys.argv) > 1 else "pad.wav")
