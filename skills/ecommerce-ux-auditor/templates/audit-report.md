# Storefront UX & Accessibility Audit — {{Store name}}

*Audited with `ecommerce-ux-auditor` (Coderina Skills) by Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

| | |
| :--- | :--- |
| **Store** | {{name}} · {{URL or repo path}} |
| **Platform** | {{Shopify theme name + version / WooCommerce + theme / Next.js + backend / other}} |
| **Audited** | {{YYYY-MM-DD}} by {{auditor or agent}} |
| **Scope** | {{pages: home, PLP, PDP, cart, checkout handoff, ...}} |
| **Widths** | {{375 · 768 · 1280 (+ 320 reflow)}} · priority: {{mobile / desktop}} |
| **Mode** | {{Live URL / Codebase / Screenshots only}} |
| **Standard** | WCAG 2.2 AA · Core Web Vitals (LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1) |

---

## 1. Summary

{{Three to five sentences. What works, what blocks sales or people, and the single most important decision for the owner. No invented numbers.}}

**Verdict:** {{Not ready / Needs work / Solid / Launch-ready}} · **Overall:** {{x.x}}/10 {{(capped: open P0)}}

## 2. Scorecard

<!-- Paste the output of: python3 scripts/scorecard.py audit/scores.json -->

| Dimension | Weight | Score | | Open P0 / P1 / P2 |
| :--- | ---: | ---: | :--- | :---: |
| First impression & anti-slop | 5% | {{ }}/10 | | |
| Navigation & search | 10% | {{ }}/10 | | |
| Merchandising (collections / PLP) | 10% | {{ }}/10 | | |
| Product detail page | 15% | {{ }}/10 | | |
| Cart & checkout | 15% | {{ }}/10 | | |
| Trust, policies & honesty | 10% | {{ }}/10 | | |
| Accessibility (WCAG 2.2 AA) | 15% | {{ }}/10 | | |
| Responsive & mobile ergonomics | 10% | {{ }}/10 | | |
| Performance & media | 10% | {{ }}/10 | | |
| **Overall (weighted)** | | **{{ }}/10** | | |

**Score rationale** (one line each, citing findings):

- **First impression:** {{ }}
- **Navigation & search:** {{ }}
- **Merchandising:** {{ }}
- **PDP:** {{ }}
- **Cart & checkout:** {{ }}
- **Trust & honesty:** {{ }}
- **Accessibility:** {{ }}
- **Mobile:** {{ }}
- **Performance & media:** {{ }}

## 3. Top 3 fixes

The three changes with the most impact for the least effort. Each one should be understandable by the store owner without reading the rest.

| # | Fix | Why it matters | Severity | Effort | Findings |
| :-: | :--- | :--- | :-: | :-: | :--- |
| 1 | {{ }} | {{ }} | P0 | S | F-01 |
| 2 | {{ }} | {{ }} | P1 | S | F-02, F-05 |
| 3 | {{ }} | {{ }} | P1 | M | F-04 |

## 4. Findings

Sorted by severity, then effort. One row per root cause.

| ID | Sev | Effort | Dimension | Finding | Where (URL + selector / file:line) | Width / state | Evidence |
| :-- | :-: | :-: | :--- | :--- | :--- | :--- | :--- |
| F-01 | P0 | S | Cart & checkout | {{ }} | {{ }} | {{ }} | `screens/{{ }}.png` |
| F-02 | P1 | S | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} |

### Finding detail

Repeat this block for every P0 and P1 (P2/P3 can stay table-only).

#### F-01 · {{Short title}} · P0 · Effort S

- **Where:** {{URL}} · `{{selector}}` — or `{{file}}:{{line}}`
- **Width / state:** {{375px, cart drawer open}}
- **Evidence:** `screens/{{ }}.png` · `snippet/{{ }}.json` → `checks.{{ }}`
- **Observed:** {{what happens}}
- **Expected:** {{what a careful store does}}
- **Impact:** {{who is affected and how}}
- **Criterion:** {{WCAG 2.2 SC x.x.x / heuristic}}
- **Fix:**

  ```{{liquid / css / tsx / php}}
  {{minimal code change, or the setting to change}}
  ```

## 5. What is working

{{Three to six specific things to keep. Owners need to know what not to break.}}

## 6. Not checked / limitations

- {{e.g. Hosted checkout beyond the first step (no test order placed)}}
- {{e.g. Screen reader pass on Android}}
- {{e.g. Field Core Web Vitals (store has no CrUX data)}}

## 7. Method

- **Capture:** screenshots at {{widths}}; `audit-snippet.js` v1.0 on {{pages}}.
- **Manual passes:** keyboard ({{browser}}, {{pages}}); screen reader ({{VoiceOver/NVDA}}, {{pages}}); 200% zoom.
- **Tools:** {{Lighthouse / PageSpeed Insights / axe / Playwright MCP / Chrome DevTools MCP}}.

---

## 8. Fix log & re-verification (Phase 6–7)

Filled in only after the owner approves fixes. Every row is re-captured at the same width and state as the original evidence.

| ID | Change made | Files / settings | Before | After | Re-check | Status |
| :-- | :--- | :--- | :--- | :--- | :--- | :-: |
| F-01 | {{ }} | `{{file:line}}` | `screens/{{ }}.png` | `after/{{ }}.png` | {{snippet count 4 → 0; keyboard pass OK}} | Verified |
| F-03 | {{ }} | {{ }} | ratio 2.95:1 | ratio 4.62:1 | `contrast.py` | Verified |

### Score after fixes

| Dimension | Before | After |
| :--- | :-: | :-: |
| {{ }} | {{ }} | {{ }} |
| **Overall** | **{{ }}** | **{{ }}** |

**Regressions checked:** {{other pages/widths re-captured; nothing else changed}}

**Remaining open:** {{list of findings not fixed, with owner decision needed}}
