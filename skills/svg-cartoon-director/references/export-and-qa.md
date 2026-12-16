# Export and QA

*Read in Stage 7. The goal is a 1080x1920 H.264 MP4 with the countdown trimmed, audio intact, and a QA pass done on a real phone.*

## Contents

1. Choose a capture route
2. Route A: screen recording
3. Route B: frame-exact capture
4. Audio: recording it, or rendering it offline
5. ffmpeg recipes
6. QA checklist
7. Post copy
8. Hand-off

---

## 1. Choose a capture route

| Route | Best for | Trade-off |
| :--- | :--- | :--- |
| **A. Screen recording** | Fast turnaround, sound included in one pass | Frame timing depends on the machine; needs crop and trim |
| **B. Frame-exact capture** | Perfect frames, any resolution, no dropped frames | Needs a headless browser and ffmpeg; audio handled separately |

Start with A. Move to B if the recording stutters or the client needs pixel-perfect output.

## 2. Route A: screen recording

1. Open `film/index.html?motion=full` in a desktop browser. Make the window tall so the stage is as large as possible; the stage letterboxes itself to 9:16.
2. Close other tabs and apps that animate; turn off notifications.
3. Start the recorder on the stage area:
   - **macOS Screenshot toolbar** (Shift-Command-5): "Record Selected Portion", drag over the stage.
   - **QuickTime Player**: File, New Screen Recording (opens the same toolbar on recent macOS).
   - **OBS Studio** ([obsproject.com](https://obsproject.com)): a display or window capture source, cropped to the stage; set the canvas to 1080x1920.
4. Press **Space** in the page. Controls vanish, the 3-2-1 countdown runs, the film plays once and holds.
5. Wait two seconds on the final frame, stop recording.
6. Trim and crop with ffmpeg (section 5).

**Audio check.** Built-in macOS screen recording options may capture only the microphone, not the page's sound. If the recording is silent, use OBS with an audio source that captures application or desktop audio (support varies by macOS version), or use route B's offline audio render and mux it in.

## 3. Route B: frame-exact capture

The template exposes `window.film`. Any browser automation tool can step through every frame and screenshot it. With Playwright (Python package `playwright`, installed separately; not stdlib):

```python
# capture_frames.py  (requires: pip install playwright && playwright install chromium)
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path("frames"); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1080, "height": 1920})
    page.goto(Path("film/index.html").resolve().as_uri() + "?motion=full")
    frames = page.evaluate("film.frames")
    fps = page.evaluate("film.fps")
    for f in range(frames + 1):
        page.evaluate(f"film.seek({f} / {fps})")
        page.screenshot(path=str(out / f"{f:04d}.png"))
    browser.close()
```

With a `1080x1920` viewport the stage scale is exactly 1, so each screenshot is the full frame. The Playwright MCP server can run the same loop from an agent session.

## 4. Audio: recording it, or rendering it offline

Because every cue is synthesized, the soundtrack can be rendered faster than real time with an `OfflineAudioContext`, then saved as WAV. Recipe (paste into the film's console after adapting the voices to take a context argument):

```js
async function renderSoundtrack(seconds, sampleRate = 48000) {
  const off = new OfflineAudioContext(2, Math.ceil(seconds * sampleRate), sampleRate);
  // build master gain + limiter on `off`, then schedule every cue at c.t (no countdown offset)
  // e.g. voices.chime(off, 6.05, { freq: 784 });
  const buf = await off.startRendering();
  return encodeWav(buf);
}

function encodeWav(buf) {
  const ch = buf.numberOfChannels, len = buf.length, rate = buf.sampleRate;
  const bytes = 44 + len * ch * 2, view = new DataView(new ArrayBuffer(bytes));
  const str = (o, s) => { for (let i = 0; i < s.length; i++) view.setUint8(o + i, s.charCodeAt(i)); };
  str(0, 'RIFF'); view.setUint32(4, bytes - 8, true); str(8, 'WAVE');
  str(12, 'fmt '); view.setUint32(16, 16, true); view.setUint16(20, 1, true);
  view.setUint16(22, ch, true); view.setUint32(24, rate, true);
  view.setUint32(28, rate * ch * 2, true); view.setUint16(32, ch * 2, true); view.setUint16(34, 16, true);
  str(36, 'data'); view.setUint32(40, len * ch * 2, true);
  const chans = []; for (let c = 0; c < ch; c++) chans.push(buf.getChannelData(c));
  let o = 44;
  for (let i = 0; i < len; i++) for (let c = 0; c < ch; c++) {
    const s = Math.max(-1, Math.min(1, chans[c][i]));
    view.setInt16(o, s < 0 ? s * 0x8000 : s * 0x7FFF, true); o += 2;
  }
  return new Blob([view], { type: 'audio/wav' });
}
```

Save the blob with a temporary link (`URL.createObjectURL`) and mux it with the frames (section 5). This also makes the audio sample-exact against the frame sequence.

## 5. ffmpeg recipes

All flags below are standard ffmpeg options. Replace file names and numbers.

**Find the stage inside a screen recording** (prints suggested `crop=` values):

```bash
ffmpeg -i recording.mov -vf cropdetect -frames:v 120 -f null - 2>&1 | grep crop= | tail -1
```

**Trim the countdown, crop, scale to 1080x1920, encode for social**:

```bash
ffmpeg -ss 3.2 -i recording.mov -t 11.5 \
  -vf "crop=1080:1920:420:80,scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" \
  -c:v libx264 -crf 18 -preset slow \
  -c:a aac -b:a 192k \
  -movflags +faststart film-1080x1920.mp4
```

`-ss` is where the film's first frame begins (countdown length plus any lead); `-t` is film length plus the held tail.

**Frames to video** (route B), converting 12 fps drawings into a 30 fps file and holding the last frame for 2 s:

```bash
ffmpeg -framerate 12 -i frames/%04d.png \
  -vf "tpad=stop_mode=clone:stop_duration=2,fps=30,format=yuv420p" \
  -c:v libx264 -crf 18 -preset slow -movflags +faststart film-silent.mp4
```

**Mux the offline soundtrack**:

```bash
ffmpeg -i film-silent.mp4 -i soundtrack.wav \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -af "apad" -shortest -movflags +faststart film-1080x1920.mp4
```

**Even out loudness** (EBU R128 normalization; pick the integrated target your channel recommends):

```bash
ffmpeg -i film-1080x1920.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k film-norm.mp4
```

**Poster frame** from the final hold:

```bash
ffmpeg -sseof -0.5 -i film-1080x1920.mp4 -frames:v 1 poster.png
```

**Verify the output**:

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt -of default=nw=1 film-1080x1920.mp4
```

Expect `h264`, `1080`, `1920`, `30/1`, `yuv420p`, then `aac` for the audio stream.

## 6. QA checklist

Watch the exported MP4 on a real phone, at arm's length, at normal brightness. Then with sound off.

**Story**

- [ ] The first second makes you want the second second
- [ ] The story is understandable with the sound off
- [ ] Every factual claim is sourced in the log, or framed as legend

**Picture**

- [ ] Shot 1 is a close-up; no unplanned shot exceeds 4 s
- [ ] Characters read at phone size; expressions are clear
- [ ] Only the locked 8 colours appear
- [ ] No faces, captions, or key props in the top, bottom, or right-side zones
- [ ] No frame shows controls, cursor, countdown, or browser UI
- [ ] The final frame holds cleanly

**Captions**

- [ ] 2–4 words each; each readable twice before it changes
- [ ] Inside the safe area, never clipped, never under the right-side buttons
- [ ] Outline visible on every background

**Sound**

- [ ] Cues land on cuts and actions, not before them
- [ ] No clipping or distortion on headphones; nothing essential lost on phone speakers
- [ ] Levels consistent across the film

**Rights and ethics**

- [ ] All characters original; nothing resembles an existing show's characters or a brand mascot
- [ ] No real living person depicted
- [ ] No third-party audio, fonts, or images in the file

**File**

- [ ] 1080x1920, H.264, yuv420p, AAC audio
- [ ] Countdown trimmed; starts on frame 1 of the film

## 7. Post copy

Write alongside the export, in the log:

| Field | Guidance |
| :--- | :--- |
| Title | The approved title, under 8 words |
| Caption / description | One line hook, one line context, no hashtag walls |
| Accessibility description | 1–3 plain sentences describing what happens visually, for alt text or a described caption |
| Credits | "Written, drawn, and scored in code by …" plus any fact sources |
| Cover frame | A `?t=` still or the poster frame; check it reads as a thumbnail |

## 8. Hand-off

Deliver to the user, never publish on their behalf:

```text
film/
  index.html                    the film (source of truth)
  export/<title>-1080x1920.mp4
  export/poster.png
  script.md  design-sheet.html  design-sheet.md  shot-list.md  production-log.md
```
