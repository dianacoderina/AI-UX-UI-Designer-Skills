# Story and Script

*Read in Stage 1 (pitching) and Stage 2 (writing). Everything here serves one goal: a stranger scrolling with the sound off understands and feels the story.*

## Contents

1. The five-pitch format
2. Hooks that work in the first second
3. Beat sheets for 10 s, 30 s, 60 s
4. Pacing math
5. Caption chunking rules
6. Fact-check protocol for true stories
7. Writing rules
8. Script deliverable skeleton

---

## 1. The five-pitch format

When the user gives a topic instead of a story, pitch five. Make them genuinely different: vary the protagonist type, the tone, and the twist.

| Field | Rule |
| :--- | :--- |
| **Title** | Under 8 words. Concrete noun beats abstract idea |
| **Logline** | One sentence: who, wants what, what stands in the way |
| **Twist** | The turn the viewer did not see coming, in one line |
| **Why vertical** | What makes it work tall and small: one character, a vertical motif (falling, climbing, stacking, hanging) |
| **Risk** | One honest weakness (needs facts checked, may feel sad, hard to read without sound) |

Example for the topic "recycling":

> **The Bottle Who Wanted to Be a Bench.** A plastic bottle rolls through a city wanting to be useful forever, and fears the bin. *Twist:* the bin is the door. *Why vertical:* a falling, tumbling journey top to bottom. *Risk:* a lot of locations for 30 s.

Present all five in a table, then recommend one with a single sentence of reasoning. The user picks.

## 2. Hooks that work in the first second

The first shot is a close-up and the first caption is a hook. Patterns, each with an original example:

| Pattern | Example first line |
| :--- | :--- |
| **In medias res** | "The kettle has three seconds left." |
| **Impossible detail** | "This snail is late for a wedding." |
| **Direct question** | "Why does the lighthouse blink twice?" |
| **Stakes up front** | "If the bread doesn't rise, the bakery closes." |
| **Contradiction** | "The quietest drum in the band." |
| **Countdown** | "Seven seconds until the bell." |

Avoid: "Once upon a time", "Did you know", a logo, a title card, a wide establishing shot, or any line that could open any video.

## 3. Beat sheets

Times are guides; the animatic decides. Each beat is at least one shot.

### 10 seconds (test scene, 3–4 shots)

| Beat | Time | Job |
| :--- | :--- | :--- |
| Hook | 0–3 s | Close-up, the character in a state of want |
| Turn | 3–6 s | Something arrives or changes |
| Payoff | 6–10 s | The new state, held, with the closing line |

### 30 seconds (9–12 shots)

| Beat | Time | Job |
| :--- | :--- | :--- |
| Hook | 0–3 s | Most intriguing moment, close-up |
| Who we follow | 3–8 s | Character and their world, one clear want |
| What goes wrong | 8–16 s | Obstacle, one escalation |
| The turn | 16–24 s | Decision or twist; the emotional peak |
| Closing line | 24–30 s | Resolution and a held final frame |

### 60 seconds (18–22 shots)

| Beat | Time | Job |
| :--- | :--- | :--- |
| Hook | 0–3 s | In medias res close-up |
| Who we follow | 3–10 s | Character, world, want |
| Inciting moment | 10–18 s | The thing that starts the story |
| Escalation | 18–35 s | Two or three attempts, each worse or bigger |
| Low point | 35–42 s | It seems lost |
| The turn / twist | 42–52 s | The surprise that reframes everything |
| Closing line | 52–60 s | One short line, held final frame |

## 4. Pacing math

Working figures used by this skill. They are planning defaults, not measurements; the animatic is the real test.

| Mode | Working rate | 10 s | 30 s | 60 s |
| :--- | :--- | :--- | :--- | :--- |
| Voiceover, calm | about 2 words/s | ~20 words | ~60 | ~120 |
| Voiceover, lively | about 2.5 words/s | ~25 | ~75 | ~150 |
| Captions only | 1–1.5 words/s on screen | 10–15 | 30–45 | 60–90 |

**Caption reading time.** Give every chunk enough time to be read twice by a slow reader.

- Minimum on screen: **0.8 s** per chunk, even for one word
- Working rule: **at least 0.3 s per word plus 0.3 s**, so a 3-word chunk stays about 1.2 s
- For kids or second-language audiences add 30–50 percent
- Character-based check: keep chunks under roughly **12–15 characters per second** of screen time; slower for young readers

`scripts/caption_timer.py` applies these rules and flags violations.

**Shot length.** 2–4 s per shot. Under 1.5 s only for deliberate fast cuts (a montage beat). Over 4 s only for an approved hold, usually the final frame.

## 5. Caption chunking rules

1. **2–4 words per chunk.** One word only for emphasis ("Gone.").
2. **Break on phrase boundaries**, after commas and before conjunctions: "Every night, / Tomo waited."
3. **Never split** a name, a number from its unit, an adjective from its noun, or a verb from its particle ("pick / up" is wrong).
4. **One idea per chunk.** If a chunk needs a comma in the middle, split it there.
5. **Caption follows the picture, never precedes it.** A chunk may land up to two frames after the action it describes, never before.
6. **Punctuation stays.** Commas and full stops help pacing; question marks are essential.
7. **Sentence case.** All caps reads as shouting and is slower to read.
8. **Width budget:** at the default 92 px size, about 13 characters fit before the engine starts shrinking the line; prefer rewording over relying on the shrink.
9. **The last chunk holds** to the end of the film.

## 6. Fact-check protocol for true stories

Short video spreads misinformation fast. If any part of the story claims to be real:

1. **List every claim** in a table: claim, type (name, date, place, number, quote, event), source, confidence.
2. **Source each claim** from a primary or reputable secondary source (museum, archive, encyclopedia with citations, the organization's own published history). Note the URL or reference.
3. **Two-source rule** for anything surprising.
4. **Unverifiable claims** are cut, or framed as legend: "The story goes…", "Legend says…".
5. **No invented quotes.** If someone "said" it on screen, it must be documented; otherwise paraphrase without quotation.
6. **Living people** never appear as characters. Refer to organizations or roles instead ("a young engineer").
7. **Historical people** appear only stylized and respectfully, and only for documented actions.
8. **Numbers** keep their original precision and unit; never round up to sound bigger.
9. Put the claims table in `film/script.md` and summarize in the log.

## 7. Writing rules

- **Present tense.** "Tomo waits", not "Tomo waited", except for a deliberate final line.
- **Concrete and visual.** Every line must suggest a picture. If you cannot storyboard it, rewrite it.
- **One protagonist.** Secondary characters exist to change the protagonist.
- **Show the want early.** By second 10 of a 60 s film we know what the character wants.
- **Cut adjectives first** when over budget, then whole sentences, never the turn.
- **Closing line** is short (2–5 words) and lands on an image, not a moral. "For everyone." beats "Kindness always spreads."
- **No brand slogans inside the story.** Brand belongs on an optional end card, after the final frame.

## 8. Script deliverable skeleton

```markdown
# <Title>

Length: 30 s · Mode: captions + cues · Channel: Reels · Audience: general

## Beats

| Beat | Time | Line (VO or caption) | What we see |
| :--- | :--- | :--- | :--- |
| Hook | 0.0–3.0 | ... | CU ... |

Word count: 54 / budget 45–75

## Caption chunks

1. ... (1.2 s)
2. ...

## Claims and sources (true stories only)

| Claim | Type | Source | Confidence |
| :--- | :--- | :--- | :--- |

## Title options

1. ...
2. ...
3. ...
```
