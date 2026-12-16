# Cinematography for Vertical SVG Shorts

*Read in Stage 4 when writing the shot list, and in Stages 5–6 when coding the camera. A vertical frame is a tall window held at arm's length: stage for one subject, one action, one idea per shot.*

## Contents

1. Shot sizes
2. Opening rule
3. Camera moves in SVG
4. Cut rhythm
5. Cuts that feel intentional
6. Screen direction and the 180-degree rule
7. Staging for vertical frames
8. Safe zones
9. Shot-list shorthand

---

## 1. Shot sizes

| Code | Name | Frames | Use for | Camera scale (subject ~400 px wide in world) |
| :--- | :--- | :--- | :--- | :--- |
| ECU | Extreme close-up | One feature: an eye, a button, a seed | Hooks, reveals, tension | 4–6x |
| CU | Close-up | Face or object fills most of the frame | Emotion, the opening shot | 2.5–3.5x |
| MCU | Medium close-up | Head and shoulders | Reactions, dialogue beats | 1.8–2.4x |
| MS | Medium shot | Whole character with room around | Action, two characters | 1.2–1.6x |
| WS | Wide shot | Character in the world | Payoffs, scale, location change | 0.9–1.2x |
| EWS | Extreme wide | World dominates | Endings, "the whole town" moments | 0.6–0.9x |

The scale column is a starting point for the starter template's camera (`s` in `camera()`), assuming the world is laid out at 1080x1920.

Alternate sizes between consecutive shots. Two cuts in a row at the same size and angle read as a jump cut.

## 2. Opening rule

**Never open on a wide.** Shot 1 is CU or ECU on the most intriguing detail of the hook line. The wide comes later as a reward, usually at the turn or the ending, when the viewer is invested in the world.

## 3. Camera moves in SVG

The camera is a transform on one `#world` group. Characters, sets, and props live in world coordinates; captions and guides live outside the world so they never move.

```js
// center the world point (cx, cy) on the stage at scale s
function setCamera(c) {
  world.setAttribute('transform',
    'translate(540 960) scale(' + c.s + ') translate(' + (-c.cx) + ' ' + (-c.cy) + ')');
}
```

| Move | Implementation | Typical range per shot |
| :--- | :--- | :--- |
| Hold (locked off) | Constant `{cx, cy, s}` | — |
| Slow push in | `s` from 1.0x to 1.06–1.12x of start, `ease.outCubic` or `inOutCubic` | Builds intimacy or tension |
| Pull out | `s` decreases | Reveal context, endings |
| Pan | `cx` changes, `s` constant | Follow a subject, reveal side information |
| Tilt (vertical pan) | `cy` changes | The natural move for vertical: falling, climbing, looking up |
| Truck with subject | `cx`/`cy` follow the subject position with lag | Chases, walks |
| Shake | Add a few px of seeded noise to `cx`/`cy` for 2–4 frames | Impacts only; disable under reduced motion |
| Parallax | Separate groups for far, mid, near layers, each moved by a fraction of the camera offset | Depth in pans |

Parallax with three layers:

```js
function setParallax(c) {
  const dx = c.cx - 540, dy = c.cy - 960;
  far.setAttribute('transform',  'translate(' + (dx * 0.6) + ' ' + (dy * 0.6) + ')');   // moves least on screen
  mid.setAttribute('transform',  'translate(' + (dx * 0.3) + ' ' + (dy * 0.3) + ')');
  // near layer: no extra offset, it moves fully with the camera
}
```

Alternative: animate the root `<svg viewBox>` instead of a group transform. It is equivalent for single-layer scenes, but a world group makes parallax and fixed overlays simpler, so the starter template uses the group.

**Rules for moves**

- One move per shot. A push in and a pan in the same 3 s shot is noise.
- Ease every move. Linear moves feel mechanical; `inOutCubic` for holds that drift, `outCubic` for arrivals.
- Keep the world larger than the visible area at every frame: oversize the background (the starter's sky rect extends 400 px past each edge).
- Moves run on the same 12 fps stepped clock as everything else, so they inherit the hand-made cadence.

## 4. Cut rhythm

| Pattern | Shot lengths | Feels |
| :--- | :--- | :--- |
| Steady | 3, 3, 3, 3 | Calm, storybook |
| Accelerating | 4, 3, 2.5, 2, 1.5 | Rising tension toward the turn |
| Breath | 2, 2, 2, 4 | Fast beats, then a held moment for emotion |
| Montage | 1–1.5 each, 3–6 shots | Time passing, attempts, lists |

Default for short vertical: **2–4 s** per shot, with the longest hold reserved for the final frame. Vary lengths; identical lengths for a whole film become a metronome.

Cut **on action** (mid-movement) or **on a sound cue**. Every cut in the starter template has a cue.

## 5. Cuts that feel intentional

| Technique | How | Example |
| :--- | :--- | :--- |
| Match cut (shape) | End shot A on a shape, start shot B on a similar shape at the same screen position | Firefly's glow becomes the moon |
| Match cut (motion) | Movement continues across the cut in the same direction | A ball rolls out right, a wheel rolls in from left |
| Eye-trace cut | Put shot B's subject where the viewer was looking at the end of shot A | Eyes look up right; cut to the firefly up right |
| Reaction cut | Action in A, face in B | Door slams; CU of the startled cat |
| Smash cut | Sudden contrast in size, tone, or sound | Quiet CU to loud EWS |

Check eye-trace in debug mode: pause on the last frame of shot A and the first of shot B; the subject's position should be close.

## 6. Screen direction and the 180-degree rule

Imagine a line between two characters (or between a character and their goal). Keep the camera on one side of it across consecutive shots, so A stays left-facing-right and B stays right-facing-left. In a flat 2D world this mostly means:

- A traveling character keeps moving in **one screen direction** for the journey (left to right reads as "forward" for many viewers)
- A character facing their goal faces the **same side** in every shot until the turn
- If you need to reverse, show the change on screen (the character turns) or cut through a neutral shot (head-on, or an ECU)

## 7. Staging for vertical frames

- **Stack, don't spread.** Vertical frames favour top-to-bottom relationships: character below, goal above; sky above, town below.
- **Eye line in the upper-middle**, roughly the top third of the safe area, so faces sit above the caption band.
- **One subject per shot**, two at most in MS. Three-character shots need a WS and simpler poses.
- **Leading room:** leave space in the direction a character looks or moves.
- **Depth by size and overlap**, not perspective: near objects big, overlapping, and bolder-lined; far objects small, thinner-lined, closer to the background tone.
- **Contrast hierarchy:** the subject is the highest-contrast thing in the frame besides the caption.

## 8. Safe zones

Platforms overlay their own UI on vertical video: status bar and account info at the top, caption text, music, and controls at the bottom, and a column of action buttons (like, comment, share) on the right. Their exact sizes differ by platform, device, and app version, and change over time, so this skill uses **conservative working margins** on the 1080x1920 frame instead of quoting official pixel values:

| Zone | Working margin | Keep out |
| :--- | :--- | :--- |
| Top | 0–220 px | Captions, faces, key action |
| Bottom | 1500–1920 px | Captions, key action; background only |
| Right | 940–1080 px (between top and bottom zones) | Captions, faces, small important props |
| Left | 0–60 px | Captions |
| **Safe area** | x 60–940, y 220–1500 | Everything that matters |

Caption band: centred at about y = 1400, inside the safe area's lower part. Faces and key action: roughly y 400–1200. When a platform publishes current guidance for a specific placement, check it before export and tighten margins if needed.

`?debug=1` in the starter template draws these zones in red, the safe area in green, and thirds lines.

## 9. Shot-list shorthand

| Term | Meaning |
| :--- | :--- |
| `CU 3.0 push` | Close-up, 3 s, slow push in |
| `MS 2.5 hold` | Medium shot, 2.5 s, locked off |
| `WS 4.0 tilt up` | Wide, 4 s, tilt from low to high |
| `ECU 1.5 shake` | Extreme close-up, 1.5 s, impact shake |
| `match→` | This shot's last frame matches the next shot's first |
| `[cue: woodblock]` | Sound on the cut |
