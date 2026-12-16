# Design Sheet — <Film title>

*Stage 3 deliverable. Pair with `film/design-sheet.html`, which renders everything below. Once approved, the palette and cast are locked.*

| Field | Value |
| :--- | :--- |
| Film | <title> |
| Length | <10 / 30 / 60> s |
| Version | v1 · <date> |
| Status | Draft / Approved on <date> |

## 1. Palette (locked, exactly 8)

| # | Token | Hex | Role | Used for |
| :-- | :--- | :--- | :--- | :--- |
| 1 | `--ink` | `#______` | Outline, darkest | Contours, caption outline, shadows |
| 2 | `--bg-deep` | `#______` | Background deep | Sky top, night, interiors |
| 3 | `--bg-mid` | `#______` | Background mid | Sky bottom, walls |
| 4 | `--light` | `#______` | Cool light | Highlights, moon, wings |
| 5 | `--surface` | `#______` | Surface light | Character bodies, paper |
| 6 | `--surface-warm` | `#______` | Surface warm | Lit states, skin, wood |
| 7 | `--accent-2` | `#______` | Accent 2 | Cheeks, one prop |
| 8 | `--accent-1` | `#______` | Accent 1 | Captions (default `#F4C543`), the "magic" |

```css
:root {
  --ink: #______; --bg-deep: #______; --bg-mid: #______; --light: #______;
  --surface: #______; --surface-warm: #______; --accent-2: #______; --accent-1: #______;
}
```

Brand mapping (if a brand palette exists): <brand token> → <role>.

Caption legibility proof: caption shown on each key background in the HTML sheet. [ ] Passed

## 2. Style rules

| Rule | Value |
| :--- | :--- |
| Outer contour | <10–14> px, round caps and joins |
| Inner lines | <5–7> px |
| Shadow | One tone: `--ink` at <15–25>% opacity |
| Grain | `feTurbulence` fractalNoise, alpha <0.10–0.20> |
| Line boil | On / Off; scale <4–8>, on twos |
| Frame rate | 12 fps stepped |

## 3. Cast

Repeat this block per character.

### <Character name>

| Field | Value |
| :--- | :--- |
| Role in story | <protagonist / helper / obstacle> |
| Personality (3 words) | <…> |
| Want | <…> |
| Shape family | <round / square / pointed; tall / wide> |
| Primitives | <e.g. ellipse body, 2 rib arcs, rounded-rect caps> |
| Size in world | <width x height px at 1080x1920> |
| Originality check | [ ] Not based on an existing character · [ ] No real person · [ ] Name is original |
| Silhouette test | [ ] Recognizable in solid ink · [ ] Key poses distinct |

**Turnaround:** front · side (or three-quarter) — see HTML sheet.

**Expressions:**

| Expression | Eyes | Brows | Mouth (path id / key) |
| :--- | :--- | :--- | :--- |
| Neutral | | | `neutral` |
| Happy | | | `smile` |
| Sad | | | `sad` |
| Surprised | | | `surprise` |
| Worried | | | `worried` |
| Determined | | | `determined` |

**Rig:**

| Group id | Moves by | Pivot (world px) |
| :--- | :--- | :--- |
| `#<name>` | translate / scale | origin |
| `#<name>-eyes` | translate, `ry` blink | — |
| `#<name>-arm-l` | rotate | <x y> |

## 4. Backgrounds

| # | Name | Act / shots | Key shapes | Caption check |
| :-- | :--- | :--- | :--- | :--- |
| 1 | <…> | Act 1, shots 1–6 | <…> | [ ] |
| 2 | <…> | Act 2 | <…> | [ ] |
| 3 | <…> | Act 3 | <…> | [ ] |

## 5. Open questions for the gate

- <…>

> **Gate — Design sheet.** "Approve the cast, palette, and backgrounds? Anything that feels off-model or too close to an existing character?"
