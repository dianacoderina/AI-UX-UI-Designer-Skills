# The 55-Tool Agent Ecosystem Directory (All Free, With Install Lines)

> *Curated reference of 55 free plugins, skills, and MCP servers across 11 teams, with original GitHub links and install commands.*
>
> **Rule of thumb:** Don't install all 55 at once. Too many tools slow agents down. Start with **2 teams** that match your role—one team this week, the next team later.

---

## Quick Picks by Role

| Your Role | Start With These 2 Teams | 5-Minute Quick Start |
| :--- | :--- | :--- |
| **UX/UI Designer & E-Commerce Builder** | **Design** + **Marketing** *(or Research)* | `UI UX Pro Max`, `Marketing Skills`, `Context7`, `gstack`, `Emil Kowalski` |
| **Creative / Video & Brand** | **Video** + **Design** | `HyperFrames`, `Hallmark`, `Emil Kowalski` |
| **Product Builder / Developer** | **Build** + **Memory** | `Superpowers`, `gstack`, `Context7`, `claude-mem` |
| **Store / Business Owner** | **Office** + **Automate** | `Anthropic Skills`, `n8n-MCP`, `GitHub MCP` |

---

## Understanding the 3 Tool Types

- **Plugin:** A bundle of skills, commands, and agents (`/plugin marketplace add owner/repo` → `/plugin install name@marketplace`).
- **Skill:** A folder of instructions (`SKILL.md`) an agent follows whenever a matching task comes up (`npx skills add owner/repo`).
- **MCP Server:** A bridge to an external tool like Chrome, Playwright, GitHub, or live docs (`claude mcp add ...`).

---

## Team 1 · Build *(Plan it, then ship it)*

1. **Superpowers** (`plugin`) — Makes agents brainstorm, plan, test, then build.
   - Link: [github.com/obra/superpowers](https://github.com/obra/superpowers) · Install: `/plugin install superpowers@claude-plugins-official`
2. **Matt Pocock Skills** (`skills`) — Engineering workflows & `grill-me` requirements testing.
   - Link: [github.com/mattpocock/skills](https://github.com/mattpocock/skills) · Install: `npx skills@latest add mattpocock/skills`
3. **gstack** (`skills` · by **Garry Tan**) — CEO/Eng/Design reviews, QA, and safety guards.
   - Link: [github.com/garrytan/gstack](https://github.com/garrytan/gstack) · Install: `/plugin marketplace add garrytan/gstack` → `/plugin install gstack@gstack`
4. **Spec Kit** (`toolkit`) — Write the spec first, then build.
   - Link: [github.com/github/spec-kit](https://github.com/github/spec-kit) · Install: `uv tool install specify-cli`
5. **BMAD Method** (`framework`) — Multi-role agile AI team (analyst, PM, architect, dev).
   - Link: [github.com/bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) · Install: `npx bmad-method install`

## Team 2 · Design *(Make it look intentional)*

6. **UI UX Pro Max** (`skill`) — Design rules, 80 styles, 194 palettes, 74 font pairs.
   - Link: [github.com/nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · Install: `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` → `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`
7. **Taste** (`skills`) — Art direction and reference images for agents.
   - Link: [github.com/Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) · Install: `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`
8. **Impeccable** (`skill` · by **Paul Bakaus**) — 68 anti-slop patterns + real design critique words.
   - Link: [github.com/pbakaus/impeccable](https://github.com/pbakaus/impeccable) · Install: `npx impeccable install`
9. **Hallmark** (`skill` · by **Together AI**) — 50 curated looks + 8-width responsive checks.
   - Link: [github.com/Nutlope/hallmark](https://github.com/Nutlope/hallmark) · Install: `npx skills add nutlope/hallmark -g`
10. **frontend-design** (`official plugin`) — Anthropic's official skill for UI/UX work.
    - Link: [github.com/anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) · Install: `/plugin install frontend-design@claude-plugins-official`

## Team 3 · Research *(See live sites & competitors)*

11. **Agent Reach** (`skill`) — Reads X, Reddit, YouTube, GitHub, and more.
    - Link: [github.com/Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) · Install: *See README*
12. **Chrome DevTools MCP** (`mcp`) — Drives and debugs a real Chrome browser.
    - Link: [github.com/ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) · Install: `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp` → `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`
13. **Playwright MCP** (`mcp`) — Clicks, types, screenshots, and tests any website.
    - Link: [github.com/microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) · Install: `claude mcp add playwright npx @playwright/mcp@latest`
14. **Firecrawl MCP** (`mcp`) — Scrapes any site into clean markdown (requires API key).
    - Link: [github.com/firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) · Install: `npx -y firecrawl-mcp`
15. **Exa MCP** (`mcp`) — AI-native web search and crawling.
    - Link: [github.com/exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server) · Install: *See README*

## Team 4 · Memory *(Stop repeating yourself)*

16. **Karpathy CLAUDE.md** (`file`) — Fixes common agent coding & over-engineering habits.
    - Link: [github.com/multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) · Install: `/plugin marketplace add forrestchang/andrej-karpathy-skills` → `/plugin install andrej-karpathy-skills@karpathy-skills`
17. **Graphify** (`tool`) — Turns code, docs, and PDFs into a single knowledge map.
    - Link: [github.com/Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) · Install: `uv tool install graphifyy`
18. **claude-mem** (`plugin`) — Persistent session-to-session memory.
    - Link: [github.com/thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) · Install: `npx claude-mem install`
19. **Context7** (`mcp`) — Up-to-date library documentation (Next.js, Tailwind, Shopify, etc.).
    - Link: [github.com/upstash/context7](https://github.com/upstash/context7) · Install: `npx ctx7 setup`
20. **Serena** (`mcp`) — Semantic code search and editing.
    - Link: [github.com/oraios/serena](https://github.com/oraios/serena) · Install: `uv tool install -p 3.13 serena-agent`

## Team 5 · Video *(Motion & Reels in code)*

21. **HyperFrames** (`skill`) — Create and edit video written as HTML.
    - Link: [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) · Install: `npx skills add heygen-com/hyperframes`
22. **OpenMontage** (`tool`) — Agentic video production system.
    - Link: [github.com/OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) · Install: *See README*
23. **Lemo-Opuscar** (`skill`) — 99 film styles made in code.
    - Link: [github.com/lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) · Install: *See README*
24. **ffmpeg-skill** (`skill`) — 41 FFmpeg tools for coding agents.
    - Link: [github.com/kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) · Install: `npx ffmpeg-skill setup`
25. **Remotion Skills** (`skills`) — Programmatic React video creation.
    - Link: [github.com/remotion-dev/skills](https://github.com/remotion-dev/skills) · Install: `npx remotion skills`

## Team 6 · Office *(Docs, slides & notes)*

26. **Anthropic Skills** (`skills`) — Word, Excel, PowerPoint, and PDF skills.
    - Link: [github.com/anthropics/skills](https://github.com/anthropics/skills) · Install: `/plugin marketplace add anthropics/skills` → `/plugin install document-skills@anthropic-agent-skills`
27. **MarkItDown** (`tool`) — Converts PDFs, Word docs, and files into clean Markdown.
    - Link: [github.com/microsoft/markitdown](https://github.com/microsoft/markitdown) · Install: `pip install 'markitdown[all]'`
28. **PPT Master** (`skill`) — Editable PowerPoint decks.
    - Link: [github.com/hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) · Install: *See README*
29. **Obsidian Skills** (`skills`) — Work inside your Obsidian vault.
    - Link: [github.com/obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · Install: `/plugin marketplace add obsidianmd/obsidian-skills` → `/plugin install obsidian@obsidian-skills`
30. **Knowledge Work** (`plugins`) — Sales, finance, legal, and HR workflows.
    - Link: [github.com/anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · Install: `claude plugin marketplace add anthropics/knowledge-work-plugins`

## Team 7 · Marketing *(E-Commerce CRO, SEO & Growth)*

31. **Marketing Skills** (`skills`) — CRO, copywriting, SEO, and analytics.
    - Link: [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · Install: `npx skills add coreyhaines31/marketingskills`
32. **Claude SEO** (`skill`) — 29 sub-skills for full SEO audits.
    - Link: [github.com/AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) · Install: `/plugin marketplace add AgriciDaniel/claude-seo` → `/plugin install claude-seo@agricidaniel-claude-seo`
33. **GEO SEO** (`skill`) — Optimize pages to be cited in AI search answers.
    - Link: [github.com/zubair-trabzada/geo-seo-claude](https://github.com/zubair-trabzada/geo-seo-claude) · Install: *See README*
34. **Claude Ads** (`skill`) — Paid-media workflows across 12 ad platforms.
    - Link: [github.com/AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) · Install: `/plugin install paid-ads --marketplace agricidaniel/claude-ads`
35. **Marketing Plugin** (`official plugin`) — Anthropic's SEO audit and brand review.
    - Link: [github.com/anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · Install: `claude plugin install marketing@knowledge-work-plugins`

## Team 8 · Agents *(Specialist personas)*

36. **Agency Agents** (`agents`) — 280+ ready-made AI specialists.
    - Link: [github.com/msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) · Install: `brew install --cask msitarzewski/agency-agents/agency-agents`
37. **wshobson Agents** (`plugins`) — Agents, skills, and commands in one.
    - Link: [github.com/wshobson/agents](https://github.com/wshobson/agents) · Install: `/plugin marketplace add wshobson/agents`
38. **Code Templates** (`cli`) — Registry of agents, hooks, and skills.
    - Link: [github.com/davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) · Install: `npx claude-code-templates@latest`
39. **Awesome Subagents** (`agents`) — 100+ specialized subagents.
    - Link: [github.com/VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) · Install: `claude plugin install voltagent-lang`
40. **SuperClaude** (`framework`) — Commands and personas for Claude Code.
    - Link: [github.com/SuperClaude-Org/SuperClaude_Framework](https://github.com/SuperClaude-Org/SuperClaude_Framework) · Install: `/plugin marketplace add SuperClaude-Org/superclaude-plugin-marketplace`

## Team 9 · Automate *(Background & workflows)*

41. **GitHub MCP** (`mcp`) — Issues, PRs, and repos from chat.
    - Link: [github.com/github/github-mcp-server](https://github.com/github/github-mcp-server) · Install: `claude mcp add github`
42. **n8n-MCP** (`mcp`) — Build and fix n8n automations.
    - Link: [github.com/czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp) · Install: `claude mcp add --transport http n8n-mcp <URL>`
43. **Task Master** (`tool`) — Breaks big projects into small tracked tasks.
    - Link: [github.com/eyaltoledano/claude-task-master](https://github.com/eyaltoledano/claude-task-master) · Install: `claude mcp add taskmaster-ai -- npx -y task-master-ai`
44. **Code Router** (`tool`) — Route each task to the right model.
    - Link: [github.com/musistudio/claude-code-router](https://github.com/musistudio/claude-code-router) · Install: `npm install -g @musistudio/claude-code-router@latest`
45. **ralph-loop** (`official plugin`) — Iterate on a prompt until completion criteria are met.
    - Link: [github.com/anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) · Install: `/plugin install ralph-loop@claude-plugins-official`

## Team 10 · Power User *(Control & cost)*

46. **T3 Code** (`app`) — Run Claude Code from your phone.
    - Link: [github.com/pingdotgg/t3code](https://github.com/pingdotgg/t3code) · Install: `brew install --cask t3-code`
47. **Magpie** (`app`) — Pool multiple AI plans.
    - Link: [github.com/yetone/magpie](https://github.com/yetone/magpie) · Install: *See README*
48. **ccusage** (`cli`) — Track token usage and costs.
    - Link: [github.com/ccusage/ccusage](https://github.com/ccusage/ccusage) · Install: `npx ccusage`
49. **ccstatusline** (`cli`) — Smart terminal status line.
    - Link: [github.com/sirmalloc/ccstatusline](https://github.com/sirmalloc/ccstatusline) · Install: `npx -y ccstatusline@latest`
50. **Community Plugins** (`market`) — Anthropic's community marketplace.
    - Link: [github.com/anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community) · Install: `claude plugin marketplace add anthropics/claude-plugins-community`

## Team 11 · Safety *(Ship safely)*

51. **skill-creator** (`official plugin`) — Build, test, and improve your own skills.
    - Link: [github.com/anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) · Install: `/plugin install skill-creator@claude-plugins-official`
52. **code-review** (`official plugin`) — Multi-agent PR review.
    - Link: [github.com/anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) · Install: `/plugin install code-review@claude-plugins-official`
53. **security-guidance** (`official plugin`) — Catches XSS, leaked secrets, and 25+ issues.
    - Link: [github.com/anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) · Install: `/plugin install security-guidance@claude-plugins-official`
54. **Claude-BugHunter** (`skills`) — 85 skills and 16 commands for bug hunting.
    - Link: [github.com/elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) · Install: `/plugin marketplace add elementalsouls/Claude-BugHunter`
55. **Trail of Bits** (`skills`) — Security research and audit workflows.
    - Link: [github.com/trailofbits/skills](https://github.com/trailofbits/skills) · Install: `/plugin marketplace add trailofbits/skills`

---

*Safety note: Always inspect what a plugin or MCP server can execute before installing, and never commit API keys into project files.*
