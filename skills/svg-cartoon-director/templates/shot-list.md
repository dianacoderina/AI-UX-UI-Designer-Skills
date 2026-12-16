# Shot List — <Film title>

*Stage 4 deliverable, updated after the animatic (Stage 5). Times in seconds. One camera move and one subject action per shot.*

| Field | Value |
| :--- | :--- |
| Length | <N> s at 12 fps (<N x 12> frames) |
| Shots | <count> (target: 10 s ≈ 3–4 · 30 s ≈ 9–12 · 60 s ≈ 18–22) |
| Version | v1 storyboard / v2 animatic / v3 final |

## Shots

| # | Time | Dur | Script line | Framing | Camera move | Subject action | Caption chunk | Sound cue |
| :-- | :--- | :-- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 0.0–3.0 | 3.0 | <hook line> | CU | slow push in | <…> | <2–4 words> / <2–4 words> | <pop on …> |
| 2 | 3.0–6.0 | 3.0 | | MS | hold | | | woodblock (cut) |
| 3 | | | | | | | | |

Framing codes: ECU · CU · MCU · MS · WS · EWS. Camera: hold · push in · pull out · pan L/R · tilt up/down · truck · shake.

## Checks

- [ ] Shot 1 is CU or ECU
- [ ] Consecutive shots change size or angle
- [ ] No shot over 4 s except the approved final hold
- [ ] At least one match cut or eye-trace cut per act
- [ ] Every cut has a sound cue (or a deliberate silence)
- [ ] Every caption chunk passes `scripts/caption_timer.py`
- [ ] Faces and captions inside the safe area in every board

## Storyboard

`film/storyboard.html`: one numbered still per shot (use `?t=<shot start + 0.5>` once the rig exists).

## Animatic notes (Stage 5)

| # | Change | Reason |
| :-- | :--- | :--- |
| | | |

## Engine arrays (paste into the build)

```js
const SHOTS = [
  { name: '1 CU  <…>', start: 0, dur: 3, camera: lt => ({ cx: 540, cy: 900, s: 2.8 }), draw: (p, lt) => {} },
];
const CAPTIONS = [
  { start: 0.2, end: 1.4, text: '<…>' },
];
const CUES = [
  { t: 3.0, sound: 'woodblock' },
];
```

> **Gate — Storyboard.** "Approve the shot list and boards? Flag any shot that feels slow, unclear, or redundant."
