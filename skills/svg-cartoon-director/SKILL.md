---
name: svg-cartoon-director
description: Directs and builds short vertical (1080x1920) animated stories drawn entirely in SVG, delivered as one self-contained HTML file with a stepped 12 fps timeline, a locked 8-colour palette, 2-4 word captions, synthesized Web Audio cues, and a record-ready Play button. Runs a studio pipeline (discovery, script, design sheet, storyboard, animatic, final build, export QA) with an approval gate at every stage, original characters only. Use when someone asks to "make a cartoon", "animate a story", "make a Reel/TikTok/Short in code", "explain this product as a short animation", "SVG animation video", "brand origin story video", "kids educational short", or wants a 10-60 second vertical animated explainer without stock art, AI raster images, or video editing software.
---

# Short-Form SVG Cartoon Director

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com)) — a seven-stage animation director workflow for code-only vertical shorts.*

Turn a story, a brand origin, or a lesson into a crisp `1080x1920` vertical short that is drawn, timed, captioned, and scored entirely in code: SVG for every line, a 12 fps stepped clock for that hand-made feel, Web Audio for every sound. No stock art, no raster slop, no editing suite. You act as the director: you pitch, you lock, you storyboard, you test the rhythm, and only then you build. The person you work with approves every stage before the next one begins, so nothing gets animated that has not first earned its place on paper.

## At a glance

| | |
| :--- | :--- |
| **Input** | A story, topic, product, or true event; target length (10–60 s); channel; brand constraints if any |
| **Output files** | `film/script.md` · `film/design-sheet.html` + `.md` · `film/shot-list.md` · `film/animatic.html` · `film/index.html` (final) · `film/production-log.md` |
| **Time** | 10 s test scene: one session. 60 s film: plan for several sessions; most of the time goes into stages 3–5 |
| **Gates** | 7 — one at the end of every stage. Never skip, never merge two gates into one reply |

## Core rules (non-negotiable)

1. **Original characters only.** Every character is invented for this story. Never copy, imitate, or "lightly adapt" characters, mascots, or signature designs from existing shows, films, games, or brands. If asked, say no and offer an original alternative with a similar *role* (for example "a cheerful helper robot", never a named one).
2. **No real living people.** Never depict a living person, even caricatured. Historical figures may appear only as respectful, clearly stylized characters, and only after the facts are checked (see the fact-check protocol in `references/story-and-script.md`).
3. **Everything is drawn in SVG.** No `<img>` of stock or AI images, no external fonts or files. One HTML file must run offline.
4. **Stage by stage, with approval.** Each stage ends at a gate. Stop, show the deliverable, ask the gate question, and wait. Silence is not approval; "looks fine, but…" is a revision request.
5. **Phone first.** Judge everything at phone size. If a shape, expression, or caption does not read at roughly 30 percent scale, it does not exist.

## When to use

- A brand or product needs a short, warm, explainable story ("how our founder started", "why this tea tastes like this", "what happens to your return")
- Kids, classroom, or museum content that needs to be friendly, captioned, and accurate
- A designer wants a Reel, TikTok, or Short made in code that they can screen-record and post
- Prototyping a mascot or character in motion before commissioning illustration
- A 10-second test scene to check whether an idea has legs

## When NOT to use

| If the need is… | Use instead |
| :--- | :--- |
| A brand identity, palette, or token system to build the film's look on | `brand-identity-system` — run it first, then import its palette into Stage 3 |
| A full website or storefront feature | `design-process-pipeline` |
| Auditing a product page, cart, or checkout | `ecommerce-ux-auditor` |
| Studying how competitors use video or motion | `competitor-design-research` |
| Live-action editing, talking-head cuts, stock footage, or long-form (> 90 s) video | A video editor, or HyperFrames / Remotion (see Pairs well with) |
| Photoreal, 3D, or lip-synced dialogue animation | Out of scope; this is flat 2D, captions first |
| Fan art, parody of an existing show, or a likeness of a real person | Decline; offer an original concept |

## The pipeline

```text
1 Discovery → 2 Script → 3 Design sheet → 4 Storyboard → 5 Animatic → 6 Final build → 7 Export & QA
   gate          gate         gate             gate           gate            gate            gate
```

Keep a running `film/production-log.md` (template: `templates/production-log.md`). Log every gate decision in one line.

---

## Stage 1 — Discovery

**Goal:** Understand the story, the audience, and the channel before anything is written or drawn.

**Steps**

1. Ask these five questions together in your first reply. Number them. Offer a default for each so a fast answer is easy.
   1. **What is the story?** A true event, brand story, folk tale, lesson, or just a topic. *Default: if only a topic, I will pitch five stories.*
   2. **How long?** 10 s test scene, 30 s, or 60 s. *Default: start with a 10 s test scene.*
   3. **Sound?** Captions and synthesized cues only, or also a voiceover script to record later. *Default: captions + cues.*
   4. **Where will it play, and for whom?** Channel (Reels, TikTok, Shorts, website hero, classroom) and audience age. *Default: Reels/Shorts, general audience.*
   5. **Any brand constraints?** Palette, mascot rules, words to avoid, required end card. *Default: none; I will propose a palette.*
2. If the answer is a topic, pitch **five stories** in the five-pitch format (`references/story-and-script.md`): title, one-line logline, the twist, why it works in vertical.
3. Restate the brief in five lines: story, length, sound, channel and audience, constraints.

**Deliverable:** The brief (and, if needed, five pitches) at the top of `film/production-log.md`.

> **Gate — Discovery.** Ask: "Is this the brief? If you had pitches, which one?" Stop. Do not write the script, name characters, or choose colours until the user confirms the brief.

---

## Stage 2 — Script

**Goal:** A tight, visual, timed script that a stranger would understand with the sound off.

**Steps**

1. **Fact-check first** if anything is real: names, dates, places, numbers. List each claim with its source in the log. If a claim cannot be verified, cut it or mark it as legend ("the story goes…").
2. Write to the beat sheet for the chosen length (`references/story-and-script.md`): **hook → who we follow → what they want → what goes wrong → the turn → one short closing line**.
3. Open with one present-tense line that drops the viewer into the most intriguing moment. No "Once upon a time", no logo, no title card first.
4. Budget words with the pacing table: about **2–2.5 spoken words per second** for voiceover (roughly 20–25 words for 10 s, 60–70 for 30 s, 130–150 for 60 s). Captions-only films can run lighter; let pictures carry beats.
5. Pre-chunk the captions: 2–4 words per chunk, break at natural phrase boundaries, never split a name or a number from its unit. `scripts/caption_timer.py` turns a script into a timed caption array and flags chunks that are too fast to read.
6. Propose **three titles under 8 words**.

**Deliverable:** `film/script.md` — beat table (beat, seconds, line, what we see), word count vs budget, caption chunks, sources, three titles.

> **Gate — Script.** Ask: "Approve the script and pick a title, or tell me which beat to change." Stop. Do not design characters until the script and title are approved.

---

## Stage 3 — Cast and palette (design sheet)

**Goal:** Lock what everything looks like so the build never improvises.

**Steps**

1. Design each character from **simple primitives** (ellipses, rounded rects, a few paths). Pass the **silhouette test**: filled solid ink, is the character still recognizable and is the pose readable? (`references/character-design.md`)
2. For each character show: **front + side (or three-quarter) turnaround**, and a **six-expression sheet** (neutral, happy, sad, surprised, worried, determined) made only by swapping eyes, brows, and mouth.
3. Mark rig pivots: every moving part gets a named group with its `transform-origin` noted (head, eyes, arm, tail).
4. Draw **three key backgrounds** (one per act), each simple enough to sit behind a caption.
5. Lock **one 8-colour palette**: 6 base tones (ink, two background tones, two surface tones, one light) + 2 accents. Write it as CSS custom properties. Check that the caption colour (`#F4C543` by default) with its dark outline reads on every background.
6. Define the **style**: bold hand-inked outlines with varied weight, flat fills, soft shadows as a single darker tone, subtle `feTurbulence` paper grain, optional line boil.
7. Build `film/design-sheet.html` (all of the above, rendered) and fill `templates/design-sheet.md` alongside it.

**Deliverable:** `film/design-sheet.html` + `film/design-sheet.md`.

> **Gate — Design sheet.** Ask: "Approve the cast, palette, and backgrounds? Anything that feels off-model or too close to an existing character?" Stop. The palette is locked from here; any later colour change sends you back to this gate.

---

## Stage 4 — Shot list and storyboard

**Goal:** Every second of the film planned as a shot, before any animation code.

**Steps**

1. Break the script into shots of **2–4 seconds** each. For 60 s expect roughly 18–22 shots; 30 s about 9–12; 10 s three or four.
2. For each shot fill the shot list (`templates/shot-list.md`): number, timecode, duration, script line, framing, camera move, subject action, caption chunk, sound cue.
3. **Never open on a wide shot.** Shot 1 is a close-up or extreme close-up on the most intriguing thing.
4. One camera move and one subject action per shot. Plan cut rhythm and at least one match cut or eye-trace cut per act (`references/cinematography.md`).
5. Stage for vertical: subject in the central safe area, key action above the caption band, nothing important under the right-side action buttons.
6. Render a **numbered storyboard grid**: one still per shot (the build's `?t=` still mode makes these free once the rig exists; before that, simple SVG thumbnails).

**Deliverable:** `film/shot-list.md` + storyboard grid (`film/storyboard.html`).

> **Gate — Storyboard.** Ask: "Approve the shot list and boards? Flag any shot that feels slow, unclear, or redundant." Stop. Do not animate until approved.

---

## Stage 5 — Animatic

**Goal:** Prove the rhythm before polishing a single frame.

**Steps**

1. Copy `assets/starter-template.html` to `film/animatic.html`.
2. Replace the cast with **rough blocks** (grey shapes at the right size and position), fill `SHOTS` with the approved timings and camera framings, `CAPTIONS` with the chunks, `CUES` with the sound plan.
3. Keep subject action to simple position changes. No expressions, no boil, no grain yet.
4. Play it at phone size with `?debug=1`. Check: every caption readable, no shot overstays, cuts land on cues, nothing in the red zones.
5. Note timing changes in the shot list and log.

**Deliverable:** `film/animatic.html` + updated `film/shot-list.md`.

> **Gate — Animatic.** Ask: "Watch it twice: does the timing feel right? Which shots should be shorter or longer?" Stop. Timings lock here; after this gate only polish changes, not rhythm.

---

## Stage 6 — Final build

**Goal:** One self-contained HTML file, record-ready.

**Steps**

1. Start from the approved animatic. Swap blocks for the design-sheet characters and backgrounds, reusing them via `<symbol>`/`<use>` or named groups (`references/character-design.md`).
2. Keep the engine contract (`references/animation-engine.md`):
   - `1080x1920` stage scaled to fit, letterboxed
   - **12 fps** stepped clock; the picture is a pure function of time
   - Caption track: 2–4 words, `#F4C543` fill with dark outline, lower third, inside the safe area, auto-fit width
   - Synthesized Web Audio cues on cuts and key actions, through a master gain and limiter (`references/web-audio-cookbook.md`)
   - **Play button**: hides all controls, 3-2-1 countdown, plays once, holds the final frame
   - `?debug=1` guides and timecode, `?t=` stills, `?mute=1`, Space to play, R to reset
   - `prefers-reduced-motion` respected (no boil, no camera drift), overridable with `?motion=full` for recording
3. Add polish only within the locked palette: line boil on twos, paper grain, one darker shadow tone, two-frame caption pop.
4. Run the build self-check: open the file, read the console (zero errors), seek to every shot start with `film.seek()`, and look at each frame.

**Deliverable:** `film/index.html`.

> **Gate — Final build.** Ask: "Play it on your phone or at phone size. Approve for export, or list notes by shot number." Stop. Address notes shot by shot; re-ask the gate after each round.

---

## Stage 7 — Export and QA

**Goal:** A clean vertical video file that passes a phone-first QA.

**Steps**

1. Record: open `film/index.html` in a browser window sized to a 9:16 area, press Play, record the stage (macOS Screenshot toolbar or QuickTime, or OBS). For frame-exact output, capture frames with a headless browser through `film.seek()`. Details in `references/export-and-qa.md`.
2. Trim the countdown and crop to 9:16 (ffmpeg recipes in the same file). Export H.264 MP4, 1080x1920.
3. Run the QA checklist: captions legible on a real phone, safe zones clear, audio levels even and never clipping, final frame holds, no copyrighted or real-person likeness, facts sourced.
4. Write the post copy: title, one-line description, alt text or description for accessibility, credits line.

**Deliverable:** `film/export/<title>-1080x1920.mp4` + QA checklist results in the log.

> **Gate — Ship.** Ask: "QA passed. Ready to post, or one more pass?" Stop. Never post or upload on the user's behalf; hand over the file and the copy.

---

## Definition of done

- [ ] Brief, script, design sheet, shot list, animatic, and final build each have a logged approval
- [ ] Every character is original; nothing resembles an existing show, mascot, or real living person
- [ ] Every factual claim in the script has a source in the log, or is framed as legend
- [ ] Shot 1 is a close-up; no shot is longer than 4 s unless approved as a hold
- [ ] Palette is exactly the locked 8 colours (plus transparent and the caption colour if it is one of them)
- [ ] Captions are 2–4 words, inside the safe area, readable at phone size, never under the right-side buttons
- [ ] The HTML runs offline from a single file with zero console errors
- [ ] Play hides controls, counts down 3-2-1, plays once, and holds the final frame
- [ ] Audio starts only after the Play gesture, peaks are controlled by the limiter, no file assets
- [ ] `prefers-reduced-motion` handled; `?debug=1`, `?t=`, `?mute=1` work
- [ ] Exported MP4 is 1080x1920 with the countdown trimmed
- [ ] Post copy includes a plain-language description for accessibility

## Anti-patterns

| Anti-pattern | Why it fails | Do this instead |
| :--- | :--- | :--- |
| Opening on a wide establishing shot or a logo | Viewers decide in the first moment; a wide says nothing yet | Open on a close-up of the most intriguing detail |
| Animating before the animatic gate | Polished shots get cut when the rhythm is wrong, wasting the most work | Rough blocks first, rhythm locked, then polish |
| Smooth 60 fps tweening everything | Reads as corporate motion graphics, not cartoon | Step the clock to 12 fps; hold key poses |
| Detailed characters (fingers, textures, thin lines) | Turns to mush at phone size | Big shapes, thick outer line, three to five features |
| New colours appearing mid-build | Film loses cohesion; palette drift is the first tell of slop | Eight locked tokens; change only via the design-sheet gate |
| Six-word captions in one chunk | Unreadable at speed | 2–4 words per chunk, chunked on phrase boundaries |
| Captions at the very bottom | Hidden under the platform's caption and UI layer | Lower third, above the bottom zone |
| Audio that starts on page load | Blocked by browser autoplay policies; surprises people | Create and resume the AudioContext inside the Play click |
| Filters re-computed on the whole stage every frame | Drops frames, ruins the recording | Grain once on a static layer; boil only on characters, on twos |
| "Inspired by" a famous character | Copyright and trust risk | Design from role and personality, not from a reference character |
| Unverified "true story" facts | Misinformation spreads fastest in short video | Fact-check protocol; cut or frame as legend |

## Worked example (abbreviated)

**Brief:** 10 s test scene, captions + cues, Reels, general audience, no brand constraints. Topic: "kindness spreads."

**Pitch picked:** *Tomo and the Spark.* A paper lantern who has never been lit waits every night; a firefly knocks on its paper; it glows, and the whole town's windows follow.

**Script (captions-only, 6 chunks):** "Every night, / Tomo waited. / Then a spark / came knocking. / Now Tomo glows / for everyone."

**Design sheet:** Tomo = one ellipse, two rib arcs, ink caps, a blush tassel; eyes and mouth swap for neutral, surprised, smile. Firefly = ink oval, moon-tone wing, spark tail. Palette: `--ink #2B2233`, `--night #1E2240`, `--dusk #3A3566`, `--moon #CFC8E8`, `--paper #F3E6C8`, `--warm #FFD98A`, accents `--blush #E9877A`, `--spark #F4C543`.

**Shot list:**

| # | Time | Framing | Camera | Action | Caption | Cue |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | 0.0–3.0 | CU on Tomo's face | slow push in | blink, glance up | Every night, / Tomo waited. | pop on blink |
| 2 | 3.0–6.0 | MS, Tomo left, room right | hold | firefly enters, eyes track, surprise | Then a spark / came knocking. | woodblock cut, whoosh, pop |
| 3 | 6.0–9.5 | WS with town | slow push in | Tomo lights, windows follow, firefly orbits | Now Tomo glows / for everyone. | kick cut, two chimes |

**Animatic note:** Shot 2 felt rushed; the firefly's approach was stretched from 1.5 s to 1.85 s. **Final:** this exact film ships as `assets/starter-template.html`.

## Pairs well with

| Tool | Use it for | Link |
| :--- | :--- | :--- |
| `brand-identity-system` (sibling) | Palette, voice, and mascot rules to feed Stage 3 | [`../brand-identity-system`](../brand-identity-system/SKILL.md) |
| `design-process-pipeline` (sibling) | Embedding the film in a landing page or product site | [`../design-process-pipeline`](../design-process-pipeline/SKILL.md) |
| `competitor-design-research` (sibling) | Studying how a category tells stories in short video before pitching | [`../competitor-design-research`](../competitor-design-research/SKILL.md) |
| `ecommerce-ux-auditor` (sibling) | Checking the PDP or landing page where the film will live | [`../ecommerce-ux-auditor`](../ecommerce-ux-auditor/SKILL.md) |
| HyperFrames | Video written as HTML when you need a render pipeline beyond screen recording | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) |
| Remotion Skills | React-based programmatic video with frame-exact rendering | [remotion-dev/skills](https://github.com/remotion-dev/skills) |
| ffmpeg-skill | Agent-driven trims, crops, encodes, and loudness passes in Stage 7 | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) |
| Playwright MCP | Automated frame capture via `film.seek()` and visual checks | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) |
| Emil Kowalski's skills | Motion taste for the UI around the film (buttons, overlays) | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| GSAP | Optional tweening library if a project already uses it; this skill's engine needs none | [gsap.com](https://gsap.com) |

More video tools: [`guides/ecosystem-55-tools.md`](../../guides/ecosystem-55-tools.md), Team 5.

## Reference files

| File | Read it when |
| :--- | :--- |
| [`references/story-and-script.md`](references/story-and-script.md) | Stage 1 (pitching) and Stage 2 (beats, pacing math, caption chunking, fact-check) |
| [`references/character-design.md`](references/character-design.md) | Stage 3, and whenever you build or rig a character in Stage 6 |
| [`references/cinematography.md`](references/cinematography.md) | Stage 4 (shot sizes, cut rhythm, vertical staging, safe zones) and camera code in Stages 5–6 |
| [`references/animation-engine.md`](references/animation-engine.md) | Before editing the starter template in Stage 5; any time timing, playback, or performance misbehaves |
| [`references/web-audio-cookbook.md`](references/web-audio-cookbook.md) | Planning the cue column in Stage 4; adding or tuning sounds in Stages 5–6 |
| [`references/export-and-qa.md`](references/export-and-qa.md) | Stage 7: recording, ffmpeg, QA checklist, post copy |
| [`templates/design-sheet.md`](templates/design-sheet.md) | Stage 3 output skeleton |
| [`templates/shot-list.md`](templates/shot-list.md) | Stage 4 output skeleton, updated in Stage 5 |
| [`templates/production-log.md`](templates/production-log.md) | Create at Stage 1; append at every gate |
| [`assets/starter-template.html`](assets/starter-template.html) | Stage 5 starting point; a complete, working 3-shot film to copy and edit |
| [`scripts/caption_timer.py`](scripts/caption_timer.py) | Stage 2 and 5: chunk a script into timed captions and flag reading-speed problems (Python 3.9+, stdlib) |
