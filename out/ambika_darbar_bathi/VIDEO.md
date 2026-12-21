---
videomd: 1
name: ambika-darbar-bathi-divine-fragrance-for-every-morning-cinematic
description: 'A warm 30-second devotional ad presents Ambika Darbar Bathi incense through a mother-and-daughter home prayer ritual, using glowing lamps and curling smoke before ending on the product pack. Made with (inferred): AI-generated video 88%, still image + pan/zoom 12%'
source:
  file: Ambika Darbar Bathi 🪔 ｜ Divine Fragrance for Every Morning ｜ Cinematic AI Ad [w2C7taWeyCY].webm
  sha256: 02c96af06eb87b811f5d17cb752bf5725b960c017dfc3057e4cc818283a729fe
  duration: 30.128
  size: 720x1280
  fps: 24.0
  aspect: '9:16'
shots: 19
lang: en
made_mix:
  ai_video: 0.8823
  still_motion: 0.1177
confidence: 0.764
readers:
- tools
- agent
open_questions: 2
generator:
  name: rea-video
  version: 0.1.0
---

# Ambika Darbar Bathi 🪔 ｜ Divine Fragrance for Every Morning ｜ Cinematic AI Ad [w2C7taWeyCY].webm

**Verdict** (inferred): Mixed production: AI-generated video 88% + still image + pan/zoom 12%; overlays: static graphics, static sticker (composited in code / an editor); audio: voice + music 147.7BPM (to confirm, leaning stock library music) + 2 sound effects; packaging: stickers / GIFs ×1
**What it says**: A warm 30-second devotional ad presents Ambika Darbar Bathi incense through a mother-and-daughter home prayer ritual, using glowing lamps and curling smoke before ending on the product pack.
**Narrative**: #01 grab attention → #02 set the scene → #03 set the mood → #04-06 add information → #07 set the mood → #08 set the scene → #09-10 set the mood → #11-12 deliver the conclusion → #13-16 set the mood → #17 deliver the conclusion → #18 add information → #19 deliver the conclusion
**Made with** (inferred, by duration): AI-generated video 88%, still image + pan/zoom 12%
**Remake**: 16 AI video shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; still-image move / static frame 3 shots → rebuilt locally

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…
- music source to confirm: most likely stock library music (63%); how to check is under “Sound”

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 1784 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 602 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 520 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 628 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 623 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/packaging.md | 250 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 6279 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 629 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 75752 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
