# Astral Age Sprint — One Minute of Star Magic

[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/sensuals/astral-age-sprint-01/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/sensuals/astral-age-sprint-01/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

Pilot episode for an 80s New Age space-magic fantasy series: Vespera, a
sorceress with a polished chrome mask and star-shaped eyes, wakes beneath a
golden sigil, hatches a star-moth from a crystal, rides a river of stars,
shatters a void-shard storm, and blooms a crystal plain back to life before
dawn.

Entry for the make.fun bounty
[Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

## What's here

- `video.mp4` — the 60-second vertical pilot (1080x1920, H.264 + original
  synth-pad soundtrack).
- `keyframes.jpg` — the judged sheet: eight stills extracted from
  `video.mp4` with the competition's exact ffmpeg commands.
- `main.py` — entrypoint; copies `keyframes.jpg` to `/output/entry.png`.
- `src/` — the source program that made the video: shot animation
  (`build_video.py`), procedural sparkle overlay (`make_sparkle.py`),
  generative synth-pad soundtrack (`synth_pad.py`), sheet builder
  (`make_sheet.py`), and local gate checks (`verify.py`).
- `prompts/shots.md` — character bible and the prompt for every shot.
- `assets/shots/` — the eight generated shot images the video animates.

## Rebuild

```sh
python3 src/build_video.py video.mp4   # rebuilds video.mp4 + keyframes.jpg
python3 src/verify.py                  # local gate checks
python3 main.py                        # writes /output/entry.png
```

All characters, visuals and sound are original to this entry. Licensed
under MIT (see `LICENSE`).
