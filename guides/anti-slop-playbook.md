# The Anti-Slop Playbook for Designers & E-Commerce Teams

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Most AI-generated websites look the same because agents are asked to **design, animate, and judge** all in one unguided prompt. The result: purple gradients, generic 3-card grids, sparkle emojis, and awkward motion.

The fix is simple: **separate the roles and run them in order.**

![The Anti-Slop Agent Workflow](../assets/workflow-diagram.svg)

---

## 1. The 3-Role Stack (In Order)

### Role 1: The Designer *(Before you build)*
Force the agent to pick fonts, colors, layout, and hierarchy **before** writing any component code.
- **Use:** [`brand-identity-system`](../skills/brand-identity-system/SKILL.md) or [`Hallmark`](https://github.com/Nutlope/hallmark) / [`UI UX Pro Max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **Sign it's working:** You see a written design plan (surface colors, type pairing, spacing, section order) and approve it before code starts.

### Role 2: The Animator *(While it builds)*
Keep motion calm, physical, and purposeful.
- **The golden rule:** **One focal moving moment per page.** Everything else stays quiet and responsive.
- **Use:** [`Emil Kowalski's emil-design-eng`](https://github.com/emilkowalski/skills) for tactile UI micro-interactions (menus, toasts, drawers, button presses) or [`GSAP skills`](https://github.com/greensock/gsap-skills) for choreographed scroll storytelling.
- **Sign it's working:** Scroll on your phone—nothing jumps, stutters, or hijacks your thumb.

### Role 3: The Reviewer *(After it's built)*
Treat the first build as a draft. Audit it against real UX, accessibility, and e-commerce conversion standards.
- **Use:** [`ecommerce-ux-auditor`](../skills/ecommerce-ux-auditor/SKILL.md), [`gstack`](https://github.com/garrytan/gstack) (`/plan-design-review` or `/design-review`), [`Web Design Guidelines`](https://github.com/vercel-labs/agent-skills), or [`unslop-anything`](https://github.com/erkamyaman/unslop-anything).
- **Sign it's working:** You get concrete, prioritized findings (contrast, mobile overflow, PDP/cart friction, AI-slop tells) and before/after verification.

---

## 2. Two Ways to Use Any Skill (No Terminal Required vs. CLI)

### Option A: Paste a Prompt in Chat (Zero Setup)
Any `SKILL.md` on GitHub can be loaded straight into Claude, Cursor, or your coding agent:

```text
Read skills/brand-identity-system/SKILL.md and follow it step by step
to create the brand identity and CSS tokens for [my store/brand].
Ask your discovery questions first and wait for my answers.
```

### Option B: Install Locally with `npx skills`
```bash
# Install Emil Kowalski's motion & design engineering skills
npx skills@latest add emilkowalski/skills

# Install Hallmark for anti-slop page looks
npx skills add nutlope/hallmark -g

# Install Vercel's Web Design Guidelines
npx skills add vercel-labs/agent-skills --skill web-design-guidelines --agent claude-code
```

---

## 3. E-Commerce Anti-Slop Checklist

Before shipping any storefront or landing page, check these 6 things:
1. **No invented proof:** Never let an agent invent `"4.9 ★ (1,240 reviews)"` or fake customer quotes.
2. **Real product hierarchy:** Price, variant swatches, and "Add to Cart" must be scannable in 2 seconds on mobile.
3. **Honest states:** Out-of-stock variants look disabled and explain why; empty cart states offer a helpful next step.
4. **No decorative icon soup:** Replace generic Lucide/emoji icon grids with real photography, clear typography, or product details.
5. **8-width responsive check:** Verify `320px`, `375px`, `480px`, `768px`, `1024px`, `1280px`, `1440px`, and `1920px`.
6. **Accessible contrast & focus:** Every button, input, and price label passes WCAG 2.2 AA (`4.5:1` text, `3:1` UI and focus indicators), and tap targets are at least `24x24px` (aim for `44x44px`).
