# crack-sde-skill

> **Pass one `SKILL.md` to any AI agent and turn it into a calibrated Senior SDE, System Design & Agentic AI Interview Coach.**

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-111827?style=flat-square)](https://agentskills.io)
[![Domains](https://img.shields.io/badge/Domains-15-2563eb?style=flat-square)](#15-domain-coverage)
[![Topics](https://img.shields.io/badge/Topics-699%2B-059669?style=flat-square)](#15-domain-coverage)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

Distilled from the 4.9k★ [SDE-Interview-and-Prep-Roadmap](https://github.com/aasthas2022/SDE-Interview-and-Prep-Roadmap) into a **progressive-disclosure Agent Skill** (`SKILL.md` + 5 lean domain modules + interviewer rubrics) that works out-of-the-box with **Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Windsurf, OpenCode**, or any chat LLM.

---

## Install in 10 Seconds

### Option 1: Universal Skill CLI (`npx`)
```bash
npx skills add Himan-D/crack-sde-skill
```

### Option 2: One-Line Installer (auto-detects Claude, Codex, Cursor, Antigravity)
```bash
curl -fsSL https://raw.githubusercontent.com/Himan-D/crack-sde-skill/main/scripts/install.sh | bash
```

### Option 3: Zero-Install (Any Chat LLM / Web Agent)
Paste [`SKILL.md`](SKILL.md) (or its raw URL) into ChatGPT, Claude, Gemini, or your agent's system prompt and say:
> *"Use this skill. Mock interview me for a Senior Backend / AI Engineer role."*

---

## What It Turns Your Agent Into

Most LLMs are passive textbooks—they dump walls of text when you ask for interview prep. **`crack-sde`** forces your agent into 4 strict coaching modes:

| Mode | Trigger Examples | What the Agent Does |
|---|---|---|
| **1. Diagnose & Plan** | *"Build me a 4-week SDE-2 prep plan"* | Calibrates role + timeline, scores gaps on a `0–4` scale, outputs a **`P0`-first** roadmap |
| **2. Mock Interview** | *"Mock interview me on System Design / DSA / Agentic AI"* | Runs a timed, **one-phase-at-a-time Socratic loop** (no solution spoilers) + ends with a `0–4` Scorecard |
| **3. Concept & Trade-off Drill** | *"Drill me on ACID isolation / LangGraph / Sliding Window"* | Teaches in 6-part interview framing (1–2 min pitch, when *not* to use, trade-offs, failure modes, code/diagram) + **2 follow-up traps** |
| **4. Progress Tracker** | *"Track my prep"* / *"Mark Consistent Hashing done"* | Maintains `sde-prep-progress.md` and blocks marking a topic done until you pass `3+` on the readiness rubric |

---

## Example Session

```text
You: Mock interview me on Agentic AI System Design.

Agent (crack-sde):
Let's run a 45-minute Agentic AI System Design loop. One phase at a time.

Prompt: Design a production code-review & bug-triage agent for a 500-engineer org
with repo tools, CI logs, and PR commenting.

Before drawing boxes:
1. Why isn't a deterministic CI pipeline enough here?
2. Give me your back-of-the-envelope numbers for daily PR volume,
   per-PR token budget, and target p95 latency.
```

---

## 15-Domain Coverage

Topics are split into **5 progressive-disclosure reference files** so your agent only loads the domain you're currently practicing—saving context window and keeping answers sharp.

| # | Domain | Items | P0 (Essential) | P1 | P2 | Module |
|---:|---|---:|---:|---:|---:|---|
| 1 | Agentic AI, LLM Engineering & AI System Design | 143 | 62 | 79 | 2 | [`01-agentic-ai-llm.md`](references/domains/01-agentic-ai-llm.md) |
| 2 | Algorithms | 89 | 31 | 37 | 21 | [`02-algorithms-and-dsa.md`](references/domains/02-algorithms-and-dsa.md) |
| 3 | Cloud, DevOps & Infrastructure | 60 | 20 | 37 | 3 | [`04-backend-data-and-infra.md`](references/domains/04-backend-data-and-infra.md) |
| 4 | Data Structures | 56 | 39 | 6 | 11 | [`02-algorithms-and-dsa.md`](references/domains/02-algorithms-and-dsa.md) |
| 5 | Databases | 79 | 22 | 57 | 0 | [`04-backend-data-and-infra.md`](references/domains/04-backend-data-and-infra.md) |
| 6 | Low-Level Design & Object-Oriented Design | 55 | 32 | 23 | 0 | [`03-system-design-and-arch.md`](references/domains/03-system-design-and-arch.md) |
| 7 | Networking | 10 | 5 | 4 | 1 | [`05-cs-fundamentals.md`](references/domains/05-cs-fundamentals.md) |
| 8 | Operating Systems | 20 | 6 | 14 | 0 | [`05-cs-fundamentals.md`](references/domains/05-cs-fundamentals.md) |
| 9 | Problem-solving and Coding | 42 | 13 | 29 | 0 | [`02-algorithms-and-dsa.md`](references/domains/02-algorithms-and-dsa.md) |
| 10 | Programming Languages and Concepts | 73 | 27 | 42 | 4 | [`05-cs-fundamentals.md`](references/domains/05-cs-fundamentals.md) |
| 11 | Security Engineering & Authentication | 52 | 25 | 27 | 0 | [`04-backend-data-and-infra.md`](references/domains/04-backend-data-and-infra.md) |
| 12 | System Architecture | 28 | 6 | 22 | 0 | [`03-system-design-and-arch.md`](references/domains/03-system-design-and-arch.md) |
| 13 | System Design | 68 | 27 | 41 | 0 | [`03-system-design-and-arch.md`](references/domains/03-system-design-and-arch.md) |
| 14 | Testing, Reliability & Observability | 52 | 24 | 28 | 0 | [`04-backend-data-and-infra.md`](references/domains/04-backend-data-and-infra.md) |
| 15 | Version Control System | 2 | 0 | 1 | 1 | [`05-cs-fundamentals.md`](references/domains/05-cs-fundamentals.md) |

*(829 checklist items = 130 sub-category headers + 699 leaf topics.)*

---

## Copy-Paste Prompts to Try Right Away

- *"Assess my readiness for an SDE-2 Backend interview in 3 weeks and build a P0-first study plan."*
- *"Run a 45-min DSA mock interview. Don't tell me the pattern upfront."*
- *"Drill me on Database Isolation Levels + MVCC, then hit me with 2 follow-up traps."*
- *"Mock interview me on designing a multi-agent research workflow with human-in-the-loop approvals."*
- *"Quiz me on Low-Level Design: design a rate limiter with extensible strategies."*

---

## Credits & Attribution

- Roadmap curriculum & priority taxonomy (`P0`/`P1`/`P2`) distilled from **[aasthas2022/SDE-Interview-and-Prep-Roadmap](https://github.com/aasthas2022/SDE-Interview-and-Prep-Roadmap)**.
- Skill architecture follows the open **[Agent Skills](https://agentskills.io)** specification.

## License

MIT — fork it, star it, pass it to your favorite agent, and go land the offer.
