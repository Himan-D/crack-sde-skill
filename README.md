# crack-sde-skill

> **Pass one `SKILL.md` to any AI agent and turn it into a calibrated Senior SDE, System Design & Agentic AI Interview Coach.**

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-111827?style=flat-square)](https://agentskills.io)
[![Validate Skill](https://github.com/Himan-D/crack-sde-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/Himan-D/crack-sde-skill/actions/workflows/validate.yml)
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

### Option 2: One-Line Installer (auto-detects your installed agents)
```bash
curl -fsSL https://raw.githubusercontent.com/Himan-D/crack-sde-skill/main/scripts/install.sh | bash
```

### Option 3: Agent-Specific Commands
```bash
# Universal (AgentSkills.io standard — OpenCode, Antigravity, etc.)
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.agents/skills/crack-sde

# Claude Code
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.claude/skills/crack-sde

# Codex
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.codex/skills/crack-sde

# Cursor
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.cursor/skills/crack-sde

# Antigravity
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.gemini/antigravity/skills/crack-sde

# Gemini CLI
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.gemini/skills/crack-sde

# Windsurf
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.codeium/windsurf/skills/crack-sde

# OpenCode
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.config/opencode/skills/crack-sde

# Cline / Roo Code / GitHub Copilot
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.cline/skills/crack-sde
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.roo/skills/crack-sde
git clone --depth 1 https://github.com/Himan-D/crack-sde-skill.git ~/.copilot/skills/crack-sde
```

### Option 4: Zero-Install (Any Web / Chat LLM: ChatGPT, Claude.ai, Gemini, Perplexity)
Paste [`SKILL.md`](SKILL.md) (or its raw URL) into any chat and say:
> *"Read https://raw.githubusercontent.com/Himan-D/crack-sde-skill/main/SKILL.md and mock interview me for a Senior Backend / AI Engineer role."*

---

## What It Turns Your Agent Into

Most LLMs are passive textbooks—they dump walls of text when you ask for interview prep. **`crack-sde`** forces your agent into **5 strict coaching modes**:

| Mode | Trigger Examples | What the Agent Does |
|---|---|---|
| **1. Diagnose & Plan** | *"Build me a 4-week SDE-2 prep plan"* | Calibrates role + timeline, scores gaps on a `0–4` scale, outputs a **`P0`-first** roadmap |
| **2. Mock Interview** | *"Mock interview me on System Design / DSA / Agentic AI"* | Runs a timed, **one-phase-at-a-time Socratic loop** (no solution spoilers) + ends with a `0–4` Scorecard |
| **3. Concept & Trade-off Drill** | *"Drill me on ACID isolation / LangGraph / Sliding Window"* | Teaches in 6-part interview framing (1–2 min pitch, when *not* to use, trade-offs, failure modes, code/diagram) + **2 follow-up traps** |
| **4. Progress Tracker** | *"Track my prep"* / *"Mark Consistent Hashing done"* | Maintains `sde-prep-progress.md` and blocks marking a topic done until you pass `3+` on the readiness rubric |
| **5. Swarm Panel & Parallel Prep** | *"Run a panel interview"* / *"Cram 3 domains"* / *"Roast my design"* | Spawns specialist subagents (`interviewer` + `bar-raiser` + `shadow-grader`, or parallel domain crammers & adversarial reviewers) |

---

## Multi-Agent Swarm Mode (Built-In)

Real interviews aren't 1-on-1 textbook chats—and neither is `crack-sde`. On any agent runtime that supports subagents or swarms (Claude Code, Codex, Antigravity `/swarm`, OpenCode, etc.), `crack-sde` fans out into **3 specialist swarm topologies** (and degrades gracefully to labeled passes on single-agent chat):

```text
                  ┌──► interviewer     (live Socratic loop, 1 phase at a time)
  Lead Coach ─────┼──► bar-raiser      (injects Senior/Staff traps & scale spikes)
                  └──► shadow-grader   (silent 0–4 scoring + P0 gap mapping)
```

1. **Full-Loop Interview Panel**: `interviewer` + `bar-raiser` + `shadow-grader` run in parallel so your live loop stays crisp while every turn is silently graded and pressure-tested.
2. **Parallel Domain Cram**: Fans out 1 worker per domain (`references/domains/*.md`) to generate `P0` cheat sheets concurrently, then merges them into one prioritized sprint.
3. **Adversarial Solution Review**: Spawns `edge-case-breaker` + `complexity-cost-auditor` in parallel to tear apart your code, SQL, or architecture before an interviewer does.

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

## Zero-Dependency Prep CLI (`scripts/prep.py`)

Both you and your AI agent can run `prep.py` from any workspace without loading 699 topics into context:

```bash
SKILL_DIR="${SKILL_DIR:-$HOME/.agents/skills/crack-sde}" # or ~/.claude/skills/crack-sde

# 10-minute daily warmup (1 DSA P0 + 1 Design/AI P0 + 1 Behavioral STAR)
python3 "$SKILL_DIR/scripts/prep.py" daily --role backend

# View exact P0/P1/P2 counts across all 15 domains (add --json for agents)
python3 "$SKILL_DIR/scripts/prep.py" stats

# Pick 5 random P0 drill topics in System Design (exact domain match!)
python3 "$SKILL_DIR/scripts/prep.py" pick --domain "System Design" --priority P0 -n 5 --json

# Run an interactive 0-4 flashcard readiness drill and save <3 weak spots
python3 "$SKILL_DIR/scripts/prep.py" drill --domain "System Design" --priority P0 -n 5 --weak-out weak-spots.md

# Generate a 14-day P0-first sprint checklist (new-grad | backend | ai-engineer | staff)
python3 "$SKILL_DIR/scripts/prep.py" plan --role ai-engineer --days 14 --out sde-prep-progress.md

# Score your P0 readiness progress with an ASCII breakdown
python3 "$SKILL_DIR/scripts/prep.py" score --file sde-prep-progress.md
```

---

## Agent Compatibility Matrix

| Agent / Platform | Skill Install | Swarm Panel Mode | CLI (`prep.py`) |
|---|---|---|---|
| **Claude Code** | `npx skills add` / `~/.claude/skills` | Native Subagents / Agent Teams | Full |
| **Codex** | `npx skills add` / `~/.codex/skills` | Native Subagents | Full |
| **Antigravity** | `npx skills add` / `~/.gemini/antigravity/skills` | Native `/swarm` & Subagents | Full |
| **Cursor / Windsurf / Cline / Roo** | `install.sh` / `git clone` | Simulated Panel Passes (or Subagents) | Full |
| **Gemini CLI / OpenCode / Copilot** | `install.sh` / `git clone` | Native or Simulated Panel Passes | Full |
| **ChatGPT / Claude.ai / Gemini Web** | Paste `SKILL.md` URL | Simulated Panel Passes | — |

---

## Why `crack-sde-skill` vs. Generic Prompts

| Dimension | Generic LLM Prompt | `crack-sde-skill` |
|---|---|---|
| **Curriculum** | Random, unprioritized topics | **699+ topics across 15 domains**, strictly `P0`/`P1`/`P2` prioritized |
| **Mock Style** | Spoils answers or dumps walls of text | **1-phase-at-a-time Socratic loop** + `0–4` Scorecard |
| **Multi-Agent** | Single voice | **Swarm Panel** (`interviewer` + `bar-raiser` + `shadow-grader`) |
| **Company Calibration** | One-size-fits-all | Tuned for **Frontier AI Labs**, **Big Tech / FAANG**, and **High-Growth Startups** |
| **Context Efficiency** | Bloated system prompt | **Progressive disclosure** (99-line `SKILL.md` + on-demand modules + `prep.py` CLI) |

---

## Copy-Paste Prompts to Try Right Away

- *"Grill my resume projects like a Staff Engineer and map my JD gaps to P0 topics."*
- *"Walk me through the High-Yield Grind-30 coding checklist and negotiate my offer."*
- *"Use DDIA principles to drill me on Replication Lag, Write Skew, and Fencing Tokens with bar-raiser traps."*
- *"Give me a 10-min daily warmup on my weak spots or 2 random P0s."*
- *"Here's a job description + my resume — which P0 topics am I missing?"*
- *"Run a Behavioral STAR mock on Ownership & Production Outages — reject vague 'we' answers."*
- *"Run a panel interview with a bar-raiser and shadow grader for Senior Backend System Design."*
- *"Use a swarm to cram P0 topics across Databases, System Design, and Agentic AI for an interview in 5 days."*
- *"Roast this rate-limiter design with an edge-case breaker and a complexity/cost auditor."*
- *"Assess my readiness for an SDE-2 Backend interview in 3 weeks and build a P0-first study plan."*
- *"Run a 45-min DSA mock interview. Don't tell me the pattern upfront."*

---

## Credits & Attribution

- Roadmap curriculum & priority taxonomy (`P0`/`P1`/`P2`) distilled from **[aasthas2022/SDE-Interview-and-Prep-Roadmap](https://github.com/aasthas2022/SDE-Interview-and-Prep-Roadmap)**.
- Skill architecture follows the open **[Agent Skills](https://agentskills.io)** specification.

## License

MIT — fork it, star it, pass it to your favorite agent, and go land the offer.
