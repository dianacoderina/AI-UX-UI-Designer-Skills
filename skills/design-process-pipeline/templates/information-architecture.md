# Information Architecture - [Project name]

Status: Draft
Approved by: [Name, YYYY-MM-DD]
Mode: [Full | Rescue]
Built from: `docs/design-brief.md` (approved [YYYY-MM-DD])

---

## 1. Sitemap

```text
/                          Home                         [P1] [nav]
├── /[section]             [Page]                       [P1] [nav]
│   └── /[section]/[slug]  [Detail] (template)          [P1]
├── /[utility]             [Page]                       [P2] [utility]
└── /404                   Not found                    [P2] [system]
```

Markers: `[P1-3]` build priority, `[nav]` `[footer]` `[utility]` `[system]`, `(template)` one design for many instances.

## 2. Navigation

| Breakpoint | Pattern | Items | Why |
| :--- | :--- | :--- | :--- |
| < 1024px | [Drawer / bottom bar] | | |
| >= 1024px | [Top links / mega menu / sidebar] | | |
| Footer | Links | | |

Header utilities: [search, account, cart]. Sticky: [yes/no, reason].

## 3. Routes and URL conventions

| Route | Framework file | Params | Notes |
| :--- | :--- | :--- | :--- |
| `/` | | | |

## 4. Page priority stacks

### [Page name] - `/route`

| Order | Content | Visible at 375px first screen? |
| :- | :--- | :--- |
| 1 | | Yes |
| 2 | | Yes |
| 3 | | No |

Progressive disclosure: [...]
States to design: [empty, error, loading, long content, missing image]

## 5. Key flows

```text
Flow: [Name] ([device])
1. [Step]
2. [Step]                → [unhappy path and recovery]
3. [Step]
```

## 6. E-commerce funnel (if applicable)

| Step | Must answer | Trust content | Unhappy paths |
| :--- | :--- | :--- | :--- |
| Discovery | | | |
| Collection | | | |
| PDP | | | |
| Cart | | | |
| Checkout handoff | | | |

## 7. Rescue only: as-is vs to-be

| As-is | Problem | To-be | Migration |
| :--- | :--- | :--- | :--- |
