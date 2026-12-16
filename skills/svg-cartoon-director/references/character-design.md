# Character Design in SVG

*Read in Stage 3 when designing the cast, and in Stage 6 when rigging. The rule underneath everything: a character must read at phone size, in silhouette, in under a second.*

## Contents

1. Originality check
2. Construction from primitives
3. The silhouette test
4. Line weight
5. Detail budget at phone size
6. Expression sheet (six swaps)
7. Turnarounds
8. Rigging: symbols, groups, pivots
9. Palette locking with CSS variables
10. Texture: paper grain and line boil
11. Design-sheet HTML skeleton

---

## 1. Originality check

Before drawing, write one line per character: **role, personality, a shape idea**. "A worried paper lantern; round, soft, tall ellipse." Then check:

- [ ] Not a named character from any show, film, game, comic, or brand, and not "like X but…"
- [ ] No signature feature borrowed from a famous character (a specific hat, ear shape, colour scheme combination, catchphrase)
- [ ] Not a real living person, even caricatured
- [ ] The name is invented and not an existing character's name

If the user asks for a known character, decline briefly and offer two original characters that fill the same role.

## 2. Construction from primitives

Build every character from three to seven shapes. Primitives keep the file small, the silhouette strong, and the rig simple.

| Shape | Reads as | Use for |
| :--- | :--- | :--- |
| Circle / ellipse | Friendly, soft, young | Heads, bodies, eyes |
| Rounded rect | Stable, dependable | Torsos, objects, caps |
| Triangle / pointed path | Energy, danger, cunning | Ears, hats, villains, sparks |
| Tall shape | Elegant, proud, anxious | Thin characters, towers |
| Wide shape | Grounded, warm, slow | Big gentle characters |

A minimal original character, layered back to front:

```html
<g id="pip">                                  <!-- a small seed sprite -->
  <ellipse class="leaf-fill line" cx="0" cy="-70" rx="22" ry="40" stroke-width="8"/>   <!-- sprout -->
  <ellipse class="paper-fill line" cx="0" cy="0" rx="70" ry="64" stroke-width="12"/>  <!-- body -->
  <g id="pip-face">
    <ellipse id="pip-eyeL" class="ink-fill" cx="-22" cy="-6" rx="9" ry="14"/>
    <ellipse id="pip-eyeR" class="ink-fill" cx="22"  cy="-6" rx="9" ry="14"/>
    <path id="pip-mouth" class="line no-fill" stroke-width="7" d="M-14 24 Q0 32 14 24"/>
  </g>
</g>
```

Class names such as `leaf-fill` map to whichever eight tokens your design sheet locks; a palette for a garden story would swap `--moon` for a leaf green.

Draw characters **around their own origin (0,0)** so `translate()` places them and `scale()`/`rotate()` pivot naturally.

## 3. The silhouette test

Temporarily set every fill and stroke of the character to ink:

```css
.silhouette-test * { fill: var(--ink) !important; stroke: var(--ink) !important; }
```

Pass if:

- [ ] You can tell who it is, from the outline alone
- [ ] Each key pose (want, surprise, joy) reads as a different shape
- [ ] Limbs or props in action poses separate from the body (negative space)
- [ ] Two characters in the same shot have clearly different silhouettes (size, height, shape family)

## 4. Line weight

Varied weight is what makes flat SVG feel hand-inked.

| Line | Stroke width (at 1080 wide) | Notes |
| :--- | :--- | :--- |
| Outer contour | 10–14 | Thickest; separates character from background |
| Inner structure (folds, ribs, seams) | 5–7 | About half the contour |
| Facial features | 7–9 | Mouth stroke; eyes are filled shapes |
| Background contours | 4–8 or none | Thinner than characters so the cast pops |

Always `stroke-linecap: round; stroke-linejoin: round`. For a tapered brush line, draw the stroke as a filled path (two edges) instead of a stroke. Use `vector-effect: non-scaling-stroke` only for UI or guides, never for characters: lines should get bolder when the camera pushes in, like ink on paper.

## 5. Detail budget at phone size

The film is seen at roughly 30–40 percent of its pixel size on a phone. Rules of thumb:

- No feature smaller than **about 12 px** at 1080 wide in a wide shot
- **Three to five features** on a face: two eyes, one mouth, optionally brows and cheeks
- No fingers in wides; mitten hands are fine
- No text inside the art (signs, labels); the caption is the only text
- Test by viewing the frame at 25 percent zoom: if a detail disappears, delete it

## 6. Expression sheet (six swaps)

Expressions are swaps, not morphs. Keep each part as a separate element and change `d`, `ry`, or visibility.

| Expression | Eyes | Brows | Mouth |
| :--- | :--- | :--- | :--- |
| Neutral | Tall ovals | Flat, resting | Slight curve |
| Happy | Ovals, or closed upward arcs | Raised | Wide upward curve |
| Sad | Ovals, lowered | Inner ends up | Downward curve |
| Surprised | Taller ovals, small highlights | High | Small "o" |
| Worried | Ovals, glance aside | Inner ends up, tilted | Wavy line |
| Determined | Ovals, lids cut flat on top | Inner ends down | Straight, firm |

Store mouth shapes in a dictionary, as the starter template does:

```js
const MOUTHS = {
  neutral:    'M518 918 Q540 926 562 918',
  smile:      'M500 905 Q540 955 580 905',
  sad:        'M505 930 Q540 900 575 930',
  surprise:   'M526 915 a14 16 0 1 0 28 0 a14 16 0 1 0 -28 0',
  worried:    'M505 920 q12 -8 24 0 t24 0 t24 0',
  determined: 'M512 920 L568 916'
};
mouth.setAttribute('d', MOUTHS[pose.mouth]);
```

Blinks: set eye `ry` to 2–3 for **two frames** at 12 fps (about 0.17 s). Add a blink every 2–4 seconds of screen time to keep characters alive.

## 7. Turnarounds

Show at least **front** and **side** (or three-quarter) on the design sheet, aligned on shared guide lines:

- Horizontal guides at top of head, eye line, widest point, feet
- Same height in every view
- In side view the face features slide toward the facing direction; the far eye may disappear
- Flip a side view with `transform="scale(-1 1)"` on a group drawn around its own origin

## 8. Rigging: symbols, groups, pivots

**Named groups** for anything that moves on its own: `#tomo`, `#tomo-eyes`, `#tomo-arm-l`. Keep nesting shallow: body > part > shape.

**Pivots.** In SVG, `rotate(a cx cy)` rotates around a point in the element's user space. Prefer that over CSS `transform-origin` for SVG, because CSS origins on SVG elements depend on `transform-box` and vary in older engines.

```js
arm.setAttribute('transform', 'rotate(' + angle + ' 610 760)');   // shoulder at 610,760
```

If you do use CSS transforms on SVG, set both:

```css
#tomo-arm { transform-box: fill-box; transform-origin: 10% 50%; }
```

**Reuse with `<symbol>` and `<use>`** for props and crowds (trees, stars, windows, background characters):

```html
<defs>
  <symbol id="tree" viewBox="-60 -160 120 170" overflow="visible">
    <rect class="ink-fill" x="-8" y="-20" width="16" height="30"/>
    <ellipse class="leaf-fill line" cx="0" cy="-80" rx="55" ry="75" stroke-width="8"/>
  </symbol>
</defs>
<use href="#tree" x="120" y="1480" width="120" height="170"/>
<use href="#tree" x="860" y="1500" width="96"  height="136"/>
```

Use `<use>` only for things that animate as a whole. Parts inside a `<use>` instance cannot be targeted individually, so hero characters are built as normal groups.

## 9. Palette locking with CSS variables

Exactly eight colours, declared once, used through classes:

```css
:root {
  --ink:   #2B2233;   /* 1 outlines, darkest */
  --night: #1E2240;   /* 2 background deep */
  --dusk:  #3A3566;   /* 3 background mid */
  --moon:  #CFC8E8;   /* 4 cool light */
  --paper: #F3E6C8;   /* 5 surface light */
  --warm:  #FFD98A;   /* 6 surface warm */
  --blush: #E9877A;   /* 7 accent 2 */
  --spark: #F4C543;   /* 8 accent 1, also caption fill */
}
.ink-fill { fill: var(--ink); }
.line     { stroke: var(--ink); }
```

Rules:

- Shadows are **a darker palette tone** or ink at low opacity, never a new hex
- Gradients use palette stops only (with `style="stop-color: var(--night)"`)
- Opacity is allowed; new hues are not
- If a brand palette exists (from `brand-identity-system`), map its tokens onto these eight roles and note the mapping in the design sheet
- Check the caption pair (`--spark` fill, `--ink` outline) on every background: the outline is what guarantees legibility, so keep it at least 18 px at the default caption size

## 10. Texture: paper grain and line boil

**Paper grain** (static, rendered once, over everything except captions):

```html
<filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7" stitchTiles="stitch"/>
  <feColorMatrix type="matrix" values="0 0 0 0 0.95  0 0 0 0 0.90  0 0 0 0 0.80  0 0 0 0.14 0"/>
</filter>
<rect width="1080" height="1920" filter="url(#grain)" pointer-events="none"/>
```

The colour matrix turns noise into faint warm specks; the last row sets alpha from the noise. Raise `0.14` for more grain, keep it under about `0.25`.

**Line boil** (the wobble of hand-redrawn lines) by displacing the character with noise and changing the noise seed on twos:

```html
<filter id="boil" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence id="boilNoise" type="turbulence" baseFrequency="0.018" numOctaves="2" seed="1" result="noise"/>
  <feDisplacementMap in="SourceGraphic" in2="noise" scale="6" xChannelSelector="R" yChannelSelector="G"/>
</filter>
```

```js
boilNoise.setAttribute('seed', String(1 + (Math.floor(frame / 2) % 3)));   // 3 drawings, on twos
```

| Setting | Effect |
| :--- | :--- |
| `scale` 3–4 | Barely there, premium |
| `scale` 6–8 | Clearly hand-made |
| `scale` > 10 | Seasick; avoid |
| `baseFrequency` 0.01–0.03 | Wobble wavelength; lower is smoother |
| Cycling 3 seeds on twos | Classic boil rhythm |

Apply boil to characters only, never to captions or the whole stage. Turn it off under `prefers-reduced-motion`.

## 11. Design-sheet HTML skeleton

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Design sheet: Tomo and the Spark</title>
<style>
  :root { /* paste the locked palette */ }
  body { margin: 0; padding: 48px; background: #EDEAE4; font: 16px/1.5 system-ui, sans-serif; color: #2B2233; }
  h2 { margin: 48px 0 16px; font-size: 14px; letter-spacing: .12em; text-transform: uppercase; }
  .row { display: flex; gap: 24px; flex-wrap: wrap; }
  .card { background: #fff; border-radius: 12px; padding: 16px; }
  .card svg { width: 240px; height: 240px; display: block; }
  .swatch { width: 120px; height: 120px; border-radius: 12px; display: flex; align-items: end; padding: 8px; box-sizing: border-box; font: 600 12px ui-monospace, monospace; }
</style>
</head>
<body>
  <h1>Tomo and the Spark</h1>
  <h2>Palette (locked)</h2>     <div class="row"><!-- 8 swatches, name + hex --></div>
  <h2>Turnaround</h2>           <div class="row"><!-- front, side --></div>
  <h2>Expressions</h2>          <div class="row"><!-- 6 cards --></div>
  <h2>Silhouettes</h2>          <div class="row"><!-- same art, .silhouette-test --></div>
  <h2>Backgrounds</h2>          <div class="row"><!-- 3 thumbnails at 9:16 --></div>
  <h2>Caption on each background</h2> <div class="row"><!-- legibility proof --></div>
</body>
</html>
```
