# Web Audio Cookbook

*Read in Stage 4 when planning the cue column, and in Stages 5–6 when adding or tuning sounds. Every sound here is synthesized at runtime: no audio files, no network, no licensing questions.*

## Contents

1. Rules
2. Signal chain: master gain and limiter
3. Envelope helper
4. Voices: woodblock, tick, soft kick, pop, chime, whoosh, pluck, rumble
5. Scheduling cues
6. Mixing levels
7. Sound design by beat
8. Troubleshooting

---

## 1. Rules

1. **Start audio from a user gesture.** Browsers block or suspend audio until the user interacts with the page. Create (or `resume()`) the `AudioContext` inside the Play click or keydown handler.
2. **Schedule, don't trigger.** Schedule every cue on `AudioContext.currentTime` at playback start. Timers (`setTimeout`) drift; the audio clock does not.
3. **Short, soft, few.** Cues punctuate; they are not a soundtrack. One cue per cut, one per key action.
4. **Everything through one master gain and a limiter**, so stacked cues never clip.
5. **Exponential ramps cannot reach zero.** Ramp to `0.0001`, or use `linearRampToValueAtTime(0, …)`.
6. **Stop every source** you start (`osc.stop(t)`), so nodes are released.

## 2. Signal chain

```js
const ctx = new (window.AudioContext || window.webkitAudioContext)();

const limiter = ctx.createDynamicsCompressor();   // hard-knee, high ratio = soft limiter
limiter.threshold.value = -10;
limiter.knee.value = 0;
limiter.ratio.value = 20;
limiter.attack.value = 0.003;
limiter.release.value = 0.15;

const master = ctx.createGain();
master.gain.value = 0.7;                           // overall level; leave headroom

master.connect(limiter);
limiter.connect(ctx.destination);

// one second of seeded white noise, reused by noise voices
const noiseBuf = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
const data = noiseBuf.getChannelData(0);
for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;   // or a seeded PRNG
```

The starter template uses a seeded generator for the noise so every playback is identical.

## 3. Envelope helper

```js
function env(param, t, peak, attack, decay) {
  param.setValueAtTime(0.0001, t);
  param.exponentialRampToValueAtTime(peak, t + attack);
  param.exponentialRampToValueAtTime(0.0001, t + attack + decay);
}

function tone(type, freq, t, peak, attack, decay) {
  const o = ctx.createOscillator(), g = ctx.createGain();
  o.type = type;                                  // 'sine' | 'triangle' | 'square' | 'sawtooth'
  o.frequency.setValueAtTime(freq, t);
  env(g.gain, t, peak, attack, decay);
  o.connect(g); g.connect(master);
  o.start(t); o.stop(t + attack + decay + 0.05);
  return o;                                       // so callers can bend the pitch
}
```

## 4. Voices

Each voice takes a start time `t` (on the audio clock) and an options object `c`.

### Woodblock (cuts)

Two short partials; the inharmonic upper one gives the wooden knock.

```js
function woodblock(t, c = {}) {
  const k = c.gain || 1, f = c.freq || 820;
  tone('triangle', f, t, 0.5 * k, 0.002, 0.08);
  tone('sine', f * 1.57, t, 0.25 * k, 0.002, 0.05);
}
```

### Tick (countdown)

```js
function tick(t, c = {}) { woodblock(t, { freq: c.high ? 1250 : 900, gain: 0.8 }); }
```

### Soft kick (big cuts, reveals, landings)

A sine with a fast downward pitch sweep.

```js
function kick(t, c = {}) {
  const o = tone('sine', 140, t, 0.9 * (c.gain || 1), 0.004, 0.3);
  o.frequency.exponentialRampToValueAtTime(45, t + 0.14);
}
```

### Pop (blinks, appearances, bubbles)

An upward sweep, very short.

```js
function pop(t, c = {}) {
  const o = tone('sine', 500, t, 0.4 * (c.gain || 1), 0.003, 0.08);
  o.frequency.exponentialRampToValueAtTime(1400, t + 0.05);
}
```

### Chime (magic, success, light turning on)

Inharmonic partials, each decaying faster than the one below.

```js
function chime(t, c = {}) {
  const k = c.gain || 1, f = c.freq || 880;
  [[1, 0.3], [2.76, 0.1], [5.4, 0.04]].forEach(([ratio, amp], i) => {
    tone('sine', f * ratio, t, amp * k, 0.004, 1.6 / (i + 1));
  });
}
```

Useful pitches (Hz): 523 (C5), 659 (E5), 784 (G5), 1047 (C6), 1175 (D6), 1568 (G6). Rising sequences feel like success; falling ones feel like loss.

### Whoosh (fast movement, entrances, transitions)

Filtered noise with a sweeping band-pass and a swell.

```js
function whoosh(t, c = {}) {
  const k = c.gain || 1, d = c.dur || 0.6;
  const src = ctx.createBufferSource(); src.buffer = noiseBuf;
  const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.Q.value = 1.2;
  bp.frequency.setValueAtTime(300, t);
  bp.frequency.exponentialRampToValueAtTime(2600, t + d);   // reverse the sweep for "away"
  const g = ctx.createGain();
  g.gain.setValueAtTime(0, t);
  g.gain.linearRampToValueAtTime(0.35 * k, t + d * 0.6);
  g.gain.linearRampToValueAtTime(0, t + d);
  src.connect(bp); bp.connect(g); g.connect(master);
  src.start(t); src.stop(t + d + 0.05);
}
```

### Pluck (footsteps, small steps, typing)

A filtered triangle with a quick filter close.

```js
function pluck(t, c = {}) {
  const o = ctx.createOscillator(), lp = ctx.createBiquadFilter(), g = ctx.createGain();
  o.type = 'triangle'; o.frequency.setValueAtTime(c.freq || 330, t);
  lp.type = 'lowpass';
  lp.frequency.setValueAtTime(3000, t);
  lp.frequency.exponentialRampToValueAtTime(300, t + 0.15);
  env(g.gain, t, 0.35 * (c.gain || 1), 0.003, 0.18);
  o.connect(lp); lp.connect(g); g.connect(master);
  o.start(t); o.stop(t + 0.25);
}
```

### Rumble (tension, low point)

Low-passed noise, slow swell.

```js
function rumble(t, c = {}) {
  const d = c.dur || 1.5;
  const src = ctx.createBufferSource(); src.buffer = noiseBuf; src.loop = true;
  const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 120;
  const g = ctx.createGain();
  g.gain.setValueAtTime(0, t);
  g.gain.linearRampToValueAtTime(0.4 * (c.gain || 1), t + d * 0.4);
  g.gain.linearRampToValueAtTime(0, t + d);
  src.connect(lp); lp.connect(g); g.connect(master);
  src.start(t); src.stop(t + d + 0.05);
}
```

## 5. Scheduling cues

```js
// inside the Play handler, after ctx.resume()
const origin = ctx.currentTime + 0.1;
for (let k = 0; k < 3; k++) tick(origin + k, { high: k === 2 });   // countdown
CUES.forEach(c => voices[c.sound](origin + 3 + c.t, c));           // film cues
```

Guard against scheduling in the past: `Math.max(t, ctx.currentTime)`.

## 6. Mixing levels

Relative peak values used in the starter template, all before the 0.7 master:

| Voice | Peak | Role |
| :--- | :--- | :--- |
| Kick | 0.9 | Biggest moments only |
| Woodblock | 0.5 + 0.25 | Every cut |
| Pop | 0.4 | Small events |
| Whoosh | 0.35 | Movement |
| Chime partials | 0.3 / 0.1 / 0.04 | Magic, success |
| Rumble | 0.4 | Tension beds, sparingly |

Listen on **phone speakers and on headphones**. Phone speakers barely reproduce the kick's low end, so a reveal should not rely on bass alone; pair it with a chime or pop.

## 7. Sound design by beat

| Beat | Cue idea |
| :--- | :--- |
| Hook | One pop or pluck on the first action; silence also works |
| Cuts | Woodblock (light), kick (big) |
| Character enters | Whoosh in, pop on landing |
| Obstacle | Rumble bed, falling chime pair |
| Turn / twist | Silence for 2–4 frames, then kick + chime |
| Ending | Rising chime sequence, last note on the final frame |

Silence is a cue. A two-frame gap before the turn makes the next sound land harder.

## 8. Troubleshooting

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| No sound at all | Context created before a gesture, still `suspended` | Create or `resume()` inside the click/keydown handler |
| No sound in the recording | Recorder not capturing system or tab audio | Enable audio capture in the recorder (see `export-and-qa.md`) |
| Clicks at start or end of a sound | Gain jumps instantly | Use the envelope; never start at full gain |
| Distortion when cues overlap | Sum exceeds full scale | Lower individual peaks or master; keep the limiter |
| Cues late on first play | Context still starting | Add a lead (`origin = now + 0.1`) and wait for `resume()` |
| `exponentialRampToValueAtTime` error | Target or start value is 0 | Use 0.0001 |
