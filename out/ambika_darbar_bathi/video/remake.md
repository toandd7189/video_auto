---
videomd: 1
part: remake
tokens: 6268
---

## Remake plan

### Step by step

This is a AI story short. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 12 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: one reference image per recurring character to lock appearance across shots: Mother, Daughter
3. **Generate**: 4 calls (27 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order; the original's dialogue was generated with the picture, so the lines go in the prompt
4. **Adapt the prompts to your model**: each unit's draft is already laid out in MiniMax H3 / H3 Max's shot, tag and audio format; refine it against the model's prompt guide before generating, or have the agent rewrite it against the guide
5. **Stills with moves**: swap in your images; the agent moves them the way the original does
6. **Edit**: follow the order and lengths in the shot list; the original has 19 shots at 1.6s each
7. **Subtitles and styled text**: timing and style under “Packaging layer”
8. **Music**: find a track at the same tempo and mood (source: to confirm, about 148 BPM, D major)
9. **Sound effects**: 2; place similar ones from a library at the times under “Sound”
10. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**16 AI video shots → 4 generation units, 4 MiniMax H3 / H3 Max calls; still-image move / static frame 3 shots → rebuilt locally**

### Generation units

- **How it is generated**: multi-shot from key frames

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–6.1s | generate 7s, trim to 6.1s | reference images |
| G2 | #5–#8 | 6.1–12.1s | 6.0s | reference images |
| G3 | #9–#12 | 12.1–18.1s | generate 7s, trim to 6.0s | reference images |
| G4 | #15, #17–#19 | 20.6–21.7s, 22.8–30.1s | generate 9s, trim to 8.4s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤10s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model also takes reference video, but key frames are used here: one key frame per shot fixes composition and look, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture; the original dialogue was generated with the picture: spoken lines are formatted into the prompt drafts
- Packaging: the sticker on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**Frames to make first (16)**

When swapping people or products, or switching to shot-by-shot image-to-video, prepare each shot's first frame as below:

| Shot | Role | How | Reference images | Save as |
|---|---|---|---|---|
| #1 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_001_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot001.png` |
| #2 | first frame | text-to-image (also serves as character anchor image) | `shots/shot_002_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot002.png` |
| #3 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_003_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot003.png` |
| #4 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_004_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot004.png` |
| #5 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_005_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot005.png` |
| #6 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_006_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot006.png` |
| #7 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_007_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot007.png` |
| #8 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_008_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot008.png` |
| #9 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_009_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot009.png` |
| #10 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_010_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot010.png` |
| #11 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #2 (locks Daughter look and outfit); `shots/shot_011_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot011.png` |
| #12 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_012_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot012.png` |
| #15 | first frame | text-to-image (or low-denoise I2I from source frame) | `shots/shot_015_first.jpg` (source first frame: composition and style reference) | `remake/redrawn/shot015.png` |
| #17 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_017_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot017.png` |
| #18 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_018_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot018.png` |
| #19 | first frame | image-to-image / reference edit (lock character look) | anchor frame from shot #1 (locks Mother look and outfit); `shots/shot_019_first.jpg` (source first frame: shot framing and pose reference) | `remake/redrawn/shot019.png` |

- **#1 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the right of the frame, camera push-in. The mother makes a small offering at the shrine as the virtual camera slowly pushes in; the brass lamp flame flickers and the sari edge shifts gently
- **#2 first frame (text-to-image (also serves as character anchor image))**
  - Image prompt: Vertical 9:16. medium shot, subject in the right of the frame, camera pull-out. The girl takes a few measured steps toward the shrine and glances toward it; the virtual camera holds a steady, gentle forward drift
- **#3 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower left of the frame, camera push-in. Hands gently arrange flowers near the lamp; the flame flickers and the camera makes a short, slow push across the brass offerings
- **#4 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the upper right of the frame. The mother lifts her hand and gently touches the girl's forehead; the girl looks up at her, both holding a quiet smile as the camera eases closer
- **#5 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the upper left of the frame, camera push-in. The mother presents the carton briefly, then draws an incense stick from it; the daughter watches quietly while the camera makes a slight push toward the package
- **#6 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. extreme close-up, subject in the upper left of the frame, camera pull-out. She lowers the incense tip to the diya, pauses as it catches, then lifts it; the child remains in the soft-focus background and the flame flickers
- **#7 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower left of the frame, camera pull-out. The framing tightens toward the glowing tip; smoke unfurls in smooth decorative curls as the ember glows, then the woman's face falls out of focus
- **#8 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the upper right of the frame, camera push-in. The mother holds the incense while the girl keeps her palms together; smoke drifts across the shrine and the camera makes a gentle lateral move
- **#9 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. The mother slowly moves the incense above the altar while the girl watches; smoke traces soft curls and the camera remains steady with a slight push
- **#10 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium close-up, subject in the lower middle of the frame, camera pan / track. The hand steadies the incense as smoke rises in elegant curls; the camera drifts slightly toward the glowing lamp and flowers
- **#11 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #2's anchor image: Vertical 9:16. close-up, subject centred in frame, camera push-in. The girl glances upward, slowly closes her eyes and lets a restrained smile form; keep the head almost still as smoke passes softly behind
- **#12 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the upper left of the frame, camera push-in. The mother looks down and gently touches the girl's shoulder; the child looks up and smiles, with a small natural head turn and a slight camera push
- **#15 first frame (text-to-image (or low-denoise I2I from source frame))**
  - Image prompt: Vertical 9:16. medium shot, subject in the lower right of the frame. The ember glows while smoke climbs and curls into soft loops; the flame flickers and the camera holds a close, steady composition
- **#17 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium close-up, subject in the upper left of the frame, camera push-in. The mother turns toward the girl; the girl looks up and smiles back. Keep the movement gentle and intimate, with the altar softly glowing in front
- **#18 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the upper middle of the frame, camera push-in. The camera slowly pushes toward the carton; the mother and child hold a prayer pose in the background as incense smoke curls beside the pack
- **#19 first frame (image-to-image / reference edit (lock character look))**
  - Image prompt: Keep the exact facial features and outfit from shot #1's anchor image: Vertical 9:16. medium shot, subject in the upper middle of the frame, camera push-in. Push slowly toward the carton as the incense smoke curls upward across the frame; keep the mother and daughter softly blurred and still behind it, ending on the package label

**G1 · shots #1–#4 · 6.1s**

- reference images: source frames of shots #1, #2, #3, #4 (subtitles erased)
- Acting #1: calm (light) · eyes lowered toward the shrine; mouth relaxed (expression in the first frame, see “Acting and emotion”)
- Acting #2: curious (light) · soft smile; gaze turns toward the shrine (expression in the first frame, see “Acting and emotion”)
- Acting #4: tender (light) · gentle smile; eyes on the girl (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] The mother makes a small offering at the shrine as the virtual camera slowly pushes in; the brass lamp flame flickers and the sari edge shifts gently.Acting (very subtle, barely visible): eyes lowered toward the shrine; mouth relaxed; kneels, leaning toward the altar with small hand movements (composition: <Picture 1>)
[Shot 2] At 00:01.542, the camera cuts to: The girl takes a few measured steps toward the shrine and glances toward it; the virtual camera holds a steady, gentle forward drift.Acting (very subtle, barely visible): soft smile; gaze turns toward the shrine; walks slowly into the room with arms relaxed at her sides (composition: <Picture 2>)
[Shot 3] At 00:03.042, the camera cuts to: Hands gently arrange flowers near the lamp; the flame flickers and the camera makes a short, slow push across the brass offerings. (composition: <Picture 3>)
[Shot 4] At 00:04.542, the camera cuts to: The mother lifts her hand and gently touches the girl's forehead; the girl looks up at her, both holding a quiet smile as the camera eases closer.Acting (very subtle, barely visible): gentle smile; eyes on the girl; leans slightly toward the child and raises one hand to touch her forehead (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · shots #5–#8 · 6.0s**

- reference images: source frames of shots #5, #6, #7, #8 (subtitles erased)
- Acting #5: calm (light) · eyes lowered toward the product; slight smile (expression in the first frame, see “Acting and emotion”)
- Acting #6: focused (light) · eyes lowered to the stick; mouth relaxed (expression in the first frame, see “Acting and emotion”)
- Acting #8: peaceful (light) · eyes lowered; faint smile (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] The mother presents the carton briefly, then draws an incense stick from it; the daughter watches quietly while the camera makes a slight push toward the package.Acting (very subtle, barely visible): eyes lowered toward the product; slight smile; holds the carton upright at chest level and begins taking an incense stick (composition: <Picture 1>)
[Shot 2] At 00:01.083, the camera cuts to: She lowers the incense tip to the diya, pauses as it catches, then lifts it; the child remains in the soft-focus background and the flame flickers.Acting (very subtle, barely visible): eyes lowered to the stick; mouth relaxed; carefully lowers the incense tip toward the diya flame (composition: <Picture 2>)
[Shot 3] At 00:02.250, the camera cuts to: The framing tightens toward the glowing tip; smoke unfurls in smooth decorative curls as the ember glows, then the woman's face falls out of focus. (composition: <Picture 3>)
[Shot 4] At 00:04.708, the camera cuts to: The mother holds the incense while the girl keeps her palms together; smoke drifts across the shrine and the camera makes a gentle lateral move.Acting (very subtle, barely visible): eyes lowered; faint smile; stands beside the child holding incense at chest height (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · shots #9–#12 · 6.0s**

- reference images: source frames of shots #9, #10, #11, #12 (subtitles erased)
- Acting #9: calm (light) · eyes lowered; relaxed expression (expression in the first frame, see “Acting and emotion”)
- Acting #11: joy (light) · gaze lifts; eyelids close; corners of mouth rise into a smile (expression in the first frame, see “Acting and emotion”)
- Acting #12: affection (light) · mother smiles down; girl looks up with a small smile (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] The mother slowly moves the incense above the altar while the girl watches; smoke traces soft curls and the camera remains steady with a slight push.Acting (very subtle, barely visible): eyes lowered; relaxed expression; holds incense near the altar while standing close to the girl (composition: <Picture 1>)
[Shot 2] At 00:01.250, the camera cuts to: The hand steadies the incense as smoke rises in elegant curls; the camera drifts slightly toward the glowing lamp and flowers. (composition: <Picture 2>)
[Shot 3] At 00:02.792, the camera cuts to: The girl glances upward, slowly closes her eyes and lets a restrained smile form; keep the head almost still as smoke passes softly behind.Acting (very subtle, barely visible): gaze lifts; eyelids close; corners of mouth rise into a smile; holds her head steady with hands outside the crop (composition: <Picture 3>)
[Shot 4] At 00:04.084, the camera cuts to: The mother looks down and gently touches the girl's shoulder; the child looks up and smiles, with a small natural head turn and a slight camera push.Acting (very subtle, barely visible): mother smiles down; girl looks up with a small smile; mother rests one hand on the girl's shoulder; girl tilts her face upward (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · shots #15, #17–#19 · 8.4s**

- reference images: source frames of shots #15, #17, #18, #19 (subtitles erased)

- these shots are separated by inserts in the cut: generate them together and put the inserts back in the edit
- Acting #17: joy (light) · smiles down at the child; girl smiles back and looks up (expression in the first frame, see “Acting and emotion”)
- Acting #18: peaceful (light) · eyes closed; slight smile (expression in the first frame, see “Acting and emotion”)

Draft prompt (in MiniMax H3 / H3 Max's layout; check it and put the final into remake/prompts.json before generating):

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Vertical 9:16; three-quarter key + fill, soft light, warm tones, background slightly soft.
[Shot 1] The ember glows while smoke climbs and curls into soft loops; the flame flickers and the camera holds a close, steady composition. (composition: <Picture 1>)
[Shot 2] At 00:01.125, the camera cuts to: The mother turns toward the girl; the girl looks up and smiles back. Keep the movement gentle and intimate, with the altar softly glowing in front.Acting (very subtle, barely visible): smiles down at the child; girl smiles back and looks up; both seated; mother turns her head toward the girl (composition: <Picture 2>)
[Shot 3] At 00:02.458, the camera cuts to: The camera slowly pushes toward the carton; the mother and child hold a prayer pose in the background as incense smoke curls beside the pack.Acting (very subtle, barely visible): eyes closed; slight smile; stands behind the child with palms together (composition: <Picture 3>)
[Shot 4] At 00:04.541, the camera cuts to: Push slowly toward the carton as the incense smoke curls upward across the frame; keep the mother and daughter softly blurred and still behind it, ending on the package label. (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**Prompt guides for MiniMax H3 / H3 Max**

- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- https://huggingface.co/MiniMaxAI/MiniMax-H3/raw/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md
- https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md
- https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md
- https://fuser.studio/articles/minimax-h3-prompt-guide
- https://fal.ai/learn/devs/minimax-h3-prompting-guide

### Local rebuild

- #13 still image + pan/zoom 1.2s; #14 still image + pan/zoom 1.2s; #16 still image + pan/zoom 1.1s: one image + the measured zoom / pan parameters, rendered straight from ffmpeg

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | Mother | calm (light) | eyes lowered toward the shrine; mouth relaxed | kneels, leaning toward the altar with small hand movements | — | expression in the first frame |
| #2 | Girl | curious (light) | soft smile; gaze turns toward the shrine | walks slowly into the room with arms relaxed at her sides | — | expression in the first frame |
| #4 | Mother | tender (light) | gentle smile; eyes on the girl | leans slightly toward the child and raises one hand to touch her forehead | — | expression in the first frame |
| #5 | Mother | calm (light) | eyes lowered toward the product; slight smile | holds the carton upright at chest level and begins taking an incense stick | — | expression in the first frame |
| #6 | Mother | focused (light) | eyes lowered to the stick; mouth relaxed | carefully lowers the incense tip toward the diya flame | — | expression in the first frame |
| #8 | Mother | peaceful (light) | eyes lowered; faint smile | stands beside the child holding incense at chest height | — | expression in the first frame |
| #9 | Mother | calm (light) | eyes lowered; relaxed expression | holds incense near the altar while standing close to the girl | — | expression in the first frame |
| #11 | Girl | joy (light) | gaze lifts; eyelids close; corners of mouth rise into a smile | holds her head steady with hands outside the crop | — | expression in the first frame |
| #12 | Mother | affection (light) | mother smiles down; girl looks up with a small smile | mother rests one hand on the girl's shoulder; girl tilts her face upward | — | expression in the first frame |
| #17 | Mother | joy (light) | smiles down at the child; girl smiles back and looks up | both seated; mother turns her head toward the girl | — | expression in the first frame |
| #18 | Mother | peaceful (light) | eyes closed; slight smile | stands behind the child with palms together | — | expression in the first frame |

- **expression in the first frame**: Get the expression right in the first frame; the prompt only describes the motion and the change
