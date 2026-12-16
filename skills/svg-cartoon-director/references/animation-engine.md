# The Animation Engine

*Read before editing `assets/starter-template.html` in Stage 5, and any time timing, playback, sync, or performance misbehaves. The engine is small on purpose: a few hundred lines of plain JavaScript, no libraries, no build step.*

## Contents

1. Design principles
2. File anatomy
3. The timeline: shots, poses, captions, cues
4. The stepped 12 fps clock
5. The render function
6. Playback state machine
7. One clock for picture and sound
8. Easing set
9. URL flags, keys, and the capture hook
10. Reduced motion
11. Performance
12. Extending the engine
13. Self-check before every gate

---

## 1. Design principles

| Principle | Why |
| :--- | :--- |
| **Picture is a pure function of time** | Same `t`, same frame. Makes stills, scrubbing, frame capture, and debugging trivial |
| **Stepped clock** | 12 fps holds give the hand-made cadence and cut DOM work to 12 updates per second |
| **Data over code** | Shots, captions, and cues are arrays; editing the film rarely touches the engine |
| **One file** | Offline, portable, archivable, easy to hand over |
| **No autoplay** | Audio and playback begin from a user gesture |

## 2. File anatomy

```text
<style>            palette tokens (EDIT), palette classes, caption style, controls
<svg id="film">
  <defs>           gradients, boil filter, grain filter, symbols
  <g id="world">   everything the camera sees (EDIT: sets, cast, props)
  grain rect       static texture over the world
  <text#caption>   caption track, outside the camera
  <g#debug>        guides + timecode (hidden unless ?debug=1)
#countdown, #controls, #status (aria-live)
<script>
  config + flags
  helpers + easing
  DOM lookups
  MOUTHS, basePose     (EDIT)
  SHOTS                (EDIT)
  CAPTIONS             (EDIT)
  CUES                 (EDIT)
  Sound                synthesized voices
  render()             pure function of time
  fit()                stage scaling
  state machine        idle → countdown → playing → done
  window.film          capture hook
```

## 3. The timeline

### Shots

```js
const SHOTS = [
  {
    name: '1 CU  Tomo waits in the dark',
    start: 0, dur: 3,
    camera: lt => ({ cx: 540, cy: 875, s: lerp(2.7, 2.9, ease.inOutCubic(seg(lt, 0, 3))) }),
    draw: (p, lt) => { if (lt >= 1.25 && lt < 1.42) p.eyeRY = 3; }
  },
  // ...
];
```

- `start` and `dur` in seconds; shots are contiguous (`start` of shot n+1 = `start + dur` of shot n). Film duration is derived from the last shot.
- `camera(lt)` returns `{cx, cy, s}`: the world point centred on stage and the zoom. `lt` is time local to the shot.
- `draw(pose, lt, t, frame)` fills a **pose object**. It never touches the DOM.

### Poses

A pose is every value a shot may change. `basePose()` returns defaults; each shot overrides what it needs; `applyPose()` writes the DOM once. This keeps shots independent: a shot never inherits state from the previous one, so seeking anywhere is safe.

```js
function basePose() {
  return { eyeDX: 0, eyeDY: 0, eyeRY: 26, mouth: 'neutral', lit: 0, windows: 0, fx: 1400, fy: 700, fScale: 1 };
}
```

When a value must carry across shots (the lantern stays lit after shot 3 begins), compute it from **film time** `t`, not from a flag set earlier.

### Captions

```js
const CAPTIONS = [
  { start: 0.2, end: 1.4, text: 'Every night,' },
  { start: 7.7, end: Infinity, text: 'for everyone.' }   // last one holds
];
```

The renderer shows the first caption whose window contains `t`, auto-shrinks it to a maximum width, and gives it a two-frame pop on entry.

### Cues

```js
const CUES = [
  { t: 3.0, sound: 'woodblock' },
  { t: 6.05, sound: 'chime', freq: 784 }
];
```

All cues are scheduled at once when playback starts, on the audio clock (see section 7). Extra properties (`freq`, `gain`, `dur`) are passed to the voice.

## 4. The stepped 12 fps clock

```js
const frame = Math.min(Math.floor(t * FPS + 1e-6), TOTAL_FRAMES);
if (frame === lastFrame) return;      // nothing new to draw
const tq = frame / FPS;               // quantized time used by everything
```

- `requestAnimationFrame` still runs at the display rate; the renderer simply ignores calls that do not cross a frame boundary.
- Everything (camera, poses, captions) uses `tq`, so a camera push also moves in 12 fps steps. That consistency is what sells the hand-made look.
- The `1e-6` guards against floating-point values such as `2.9999999` landing on the previous frame.
- **On ones / on twos:** at 12 fps every frame is a new drawing ("ones"). For slower, more stylized motion, quantize a value to every second frame: `const f2 = frame - (frame % 2)`. Line boil uses twos by design.
- Want smoother motion for a specific brand? Set `FPS = 24`. Keep boil on twos of 12 by computing its seed from `Math.floor(t * 6)`.

## 5. The render function

```js
function render(tIn) {
  const t = clamp(tIn, 0, DURATION);
  const frame = Math.min(Math.floor(t * FPS + 1e-6), TOTAL_FRAMES);
  if (frame === lastFrame) return;
  lastFrame = frame;
  const tq = frame / FPS;
  const idx = shotIndexAt(tq), shot = SHOTS[idx], lt = tq - shot.start;
  setCamera(shot.camera(REDUCED ? 0 : lt));
  const pose = basePose();
  shot.draw(pose, lt, tq, frame);
  applyPose(pose, frame);
  drawStars(frame); drawBoil(frame); drawCaption(tq, frame); drawDebug(frame, tq, idx);
}
```

To force a redraw of the same frame (after toggling debug, for instance), set `lastFrame = -1` first.

## 6. Playback state machine

```text
idle ──Play/Space──▶ countdown (3 s, ticks) ──▶ playing ──t ≥ DURATION──▶ done (final frame held)
  ▲                                                                          │
  └──────────────────────────────── R ───────────────────────────────────────┘
idle ──Arrow keys (debug)──▶ scrub ──Space──▶ countdown
?t=…  ──▶ still (no controls)
```

- `start()` sets `state = 'countdown'` **synchronously** before any `await`, so a double press (click plus Space) cannot start twice.
- Controls hide the moment playback is requested, so the recording never shows them.
- At the end, the renderer draws exactly `DURATION` and stops scheduling frames. The final frame stays on screen until reset; trim the recording wherever you like.

## 7. One clock for picture and sound

When audio is running, the engine reads time from `AudioContext.currentTime`, the same clock the cues are scheduled on. Picture and sound cannot drift apart, even if the tab stutters.

```js
function now() { return useAudioClock ? Sound.ctx.currentTime : performance.now() / 1000; }

origin = now() + 0.1;                          // small lead so the first cue is not late
CUES.forEach(c => Sound.play(c.sound, origin + COUNTDOWN + c.t, c));
// in the loop:
const el = now() - origin;                     // seconds since origin
render(el - COUNTDOWN);
```

If the context cannot start (muted via `?mute=1`, blocked, or unsupported), `useAudioClock` is false and the wall clock drives the picture.

## 8. Easing set

```js
const ease = {
  linear:     p => p,
  outCubic:   p => 1 - Math.pow(1 - p, 3),                                    // arrivals, reveals
  inOutCubic: p => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2), // camera drifts
  outBack:    p => { const c1 = 1.70158, c3 = c1 + 1;                          // pops with overshoot
                     return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2); }
};
const seg = (t, a, b) => clamp((t - a) / (b - a));   // 0..1 progress of t through [a, b]
```

Pattern: `lerp(from, to, ease.outCubic(seg(lt, start, end)))`. For cartoon timing, favour **fast-in, slow-settle** (`outCubic`, `outBack`) for character actions and gentle `inOutCubic` for the camera.

Classic principles, mapped to code:

| Principle | In this engine |
| :--- | :--- |
| Anticipation | A 2–3 frame move opposite to the action before it starts |
| Squash and stretch | Scale `x` up and `y` down on impact (keep area roughly constant), back over 2–3 frames |
| Overshoot and settle | `ease.outBack` |
| Holds | Keep a pose for 6–12 frames on key emotions |
| Secondary action | Tassel, wings, or ears offset by 1–2 frames from the main action |

## 9. URL flags, keys, and the capture hook

| Flag | Effect |
| :--- | :--- |
| `?debug=1` | Safe-zone guides, thirds, timecode (frame, seconds, shot) |
| `?t=4.25` | Render one still at 4.25 s, no controls (storyboard frames, posters) |
| `?mute=1` | No audio; wall clock drives the picture |
| `?motion=full` | Ignore `prefers-reduced-motion` (use when recording) |

| Key | Effect |
| :--- | :--- |
| Space / Enter | Play |
| R | Reset after the film ends or while scrubbing |
| Left / Right (debug, idle) | Step one frame; Shift steps one second |

`window.film` exposes `fps`, `duration`, `frames`, `shots`, `seek(t)`, and `debug(on)`. A headless browser can capture every frame deterministically:

```js
// pseudo-code for any browser automation tool
for (let f = 0; f <= film.frames; f++) {
  await page.evaluate(f => film.seek(f / film.fps), f);
  await page.screenshot({ path: `frames/${String(f).padStart(4, '0')}.png` });
}
```

Then assemble with ffmpeg (see `export-and-qa.md`).

## 10. Reduced motion

```js
const REDUCED = params.get('motion') !== 'full' &&
  window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
```

When reduced: line boil filter removed, camera holds at each shot's opening framing, caption pop off. Story motion (a character moving to their goal) stays, because it carries meaning. For recording, add `?motion=full` so the exported video has the intended motion.

## 11. Performance

| Do | Avoid |
| :--- | :--- |
| Update attributes only on frame change (12 per second) | Rewriting `innerHTML` per frame |
| Keep node count low: primitives and `<use>` | Hundreds of tiny paths per character |
| Grain on one static layer, rendered once | Animating turbulence over the whole stage |
| Boil only on characters, on twos | Displacement filters on backgrounds |
| `toFixed(2)` on transform numbers | Long float strings in every attribute |
| Gradients and opacity for glow | Large `feGaussianBlur` animated per frame |
| One `requestAnimationFrame` loop | `setInterval` timers per element |

If frames drop during recording: close other tabs, turn off boil, record at a smaller window size and upscale, or capture frame by frame with `film.seek()`.

`will-change: transform` helps HTML elements that move; it has little effect on SVG internals, so do not sprinkle it everywhere.

## 12. Extending the engine

- **More characters:** add their groups to the world, add their fields to `basePose()`, write them in `applyPose()`.
- **Per-shot sets:** put each set in its own group and toggle `display` in `applyPose()` from a `pose.set` value.
- **Transitions:** a full-frame rect in ink outside the world; animate its opacity across a cut for a dip to black, or scale a circle mask for an iris.
- **Subtitles for voiceover:** the same `CAPTIONS` array, timed to the recorded VO.
- **Optional end card:** a final shot with brand mark drawn in SVG; keep it under 2 s.

## 13. Self-check before every gate

- [ ] Open the file; console shows zero errors and warnings from the page
- [ ] `film.seek()` to the first frame of every shot and look at it
- [ ] `?debug=1`: every caption inside the green safe area, faces outside red zones
- [ ] Play once with sound: cues land on cuts, nothing clips or distorts
- [ ] Final frame holds; R resets; Space does nothing during playback
- [ ] Emulate reduced motion (browser devtools rendering panel): no boil, no camera drift
- [ ] Brace balance and a careful read of every edited function (no build step means no compiler to catch typos)
