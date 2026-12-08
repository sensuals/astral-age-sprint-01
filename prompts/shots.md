# Astral Age Sprint — shot prompts and animation plan

The pilot is eight shots of 7.5 seconds (60 seconds total). Each shot is a
generated painterly image animated with a genuine camera move (push-in,
pull-back or pan via ffmpeg zoompan on a 2x upscale) plus a procedural
twinkling-star overlay, so every sampled still is a frame of a shot that
truly plays. Sheet samples land at the centre of each shot.

## Character bible (repeated in every shot prompt)

Vespera, a tall serene space sorceress whose face is a polished chrome oval
mask with two glowing star-shaped eyes, seen from the front, wearing a deep
violet cloak embroidered with silver constellations, holding a tall chrome
staff topped with a floating teal crystal. A small glowing golden star-moth
with translucent crystal wings and a bright core of light in its body.

Style line: lush painterly airbrushed 1980s New Age space magic fantasy
illustration, richly detailed cosmic nebula skies, glowing golden sigils,
crystals, chrome and neon light, gold teal and emerald palette, sense of
wonder, clean sharp vertical 9:16 composition, no text, no letters, no
logos, no real people.

## Shots

1. **The awakening** (push-in). Extreme close-up of Vespera's chrome oval
   mask filling the frame, star-shaped eyes blazing with golden starlight,
   gold and teal nebula reflected in the chrome.
2. **The sigil opens** (pull-back). Vespera stands facing the camera on a
   floating chrome-ringed island above teal nebula clouds, raising her
   staff as a huge golden sigil ring opens in the sky and teal crystals
   rise around her.
3. **The moth is born** (push-in). A teal crystal cracks open with golden
   light in the foreground and the star-moth emerges, circling her staff
   crystal while she watches from the front.
4. **The planet flight** (pan). Vespera flies through a nebula sea toward
   a huge ringed planet, cloak streaming, the star-moth large beside her
   leaving a sparkling trail above floating crystal islands.
5. **The eclipse storm** (push-in). Full-body on a cracked crystal plain
   under a dark eclipse ring and red-violet storm sky; facing the camera
   she raises her staff as the moth, wings spanning the frame, bursts
   into a dome of golden sigil light that shatters the obsidian shards.
6. **The planting** (pull-back). She kneels and plants her staff into the
   cracked plain; rings of teal light ripple out and crystal flowers begin
   to bloom around her.
7. **The blooming** (pan). Full-body three-quarter view: Vespera stands
   over the plain in full bloom, a river of light winding to a ringed
   planet at dawn under an aurora sigil sky, the moth spiralling up a
   column of light beside her.
8. **The return** (push-in). Dawn three-quarter close-up: the moth rests
   on her shoulder, her completed sigil halo turns behind her head, pink
   and gold nebula dawn over the bloomed plain.

## Sound

Original generative synth pads (`src/synth_pad.py`): detuned analog-style
chords, one per shot, with a pluck motif that returns at the moth's birth
and the dawn return. No samples, no existing music.
