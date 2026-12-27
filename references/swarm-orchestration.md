# Multi-Agent Swarm Orchestration for Interview Prep

Use this guide when the user asks for a **panel interview**, **multi-agent prep**, **adversarial review**, or **parallel cramming** across multiple domains.

## Host Capability Detection

- **If your runtime supports subagents or swarms** (e.g., `invoke_subagent`, `swarm`, `Agent`, or parallel workers): spawn the specialist workers below in parallel and coordinate their outputs.
- **If your runtime is single-agent** (e.g., web chat): simulate the exact same specialist roles explicitly in distinct labeled passes without skipping the adversarial checks.

---

## Swarm Topology 1: Full-Loop Interview Panel (Best for Mock Interviews)

Spawn 3 specialist roles coordinated by you (the **Lead Coach**):

| Worker | Ownership | Brief |
|---|---|---|
| **`interviewer`** | Live Socratic loop | Runs the 45-min simulation one phase at a time. Never dumps solutions. Adapts difficulty based on `bar-raiser` signals. |
| **`bar-raiser`** | Adversarial follow-ups | Watches candidate responses and crafts 1–2 sharp senior traps (e.g., hot keys, split-brain, OOM, token-cost blowup, race conditions). |
| **`shadow-grader`** | Silent `0–4` scoring | Scores each turn against `references/mock-interview-rubrics.md`, logs exact missed edge cases, and maps gaps to `P0` topics in `references/domains/`. |

**Coordination Loop:**
1. `interviewer` poses Phase 1 -> wait for user.
2. On user reply, send response to `shadow-grader` (score + gap log) and `bar-raiser` (decide if a follow-up trap is warranted) in parallel.
3. Feed `bar-raiser`'s trap (if any) into `interviewer`'s next prompt.
4. At interview end, synthesize `shadow-grader`'s log into the final Scorecard + `P0` drill list.

---

## Swarm Topology 2: Parallel Domain Cram (Best for Study Plans & Crash Prep)

When the user has limited time and needs deep prep across multiple domains (e.g., *"Prep me on Databases, System Design, and Agentic AI in 1 shot"*):

1. **Shard by Domain** — Spawn 1 worker per requested domain, each reading **only** its assigned file in `references/domains/`.
2. **Enforce Uniform Output** — Every worker returns its top 5–8 **`P0`** topics formatted in the 6-Point Interview Readiness Standard (1–2 min pitch, when not to use, trade-offs, failure modes, minimal code/diagram, 2 follow-up traps).
3. **Synthesize** — Merge into a single prioritized schedule ordered by role weight and dependencies.

---

## Swarm Topology 3: Adversarial Solution Review (Best for Code & Design Critiques)

When the user pastes code, SQL, or a system design for review:

Spawn 2 parallel reviewers:
- **`edge-case-breaker`**: Hunts for off-by-one bugs, null/empty inputs, concurrency races, deadlocks, single points of failure, and missing fallbacks/stop conditions.
- **`complexity-cost-auditor`**: Verifies time/space Big-O, QPS, p95 latency, memory footprint, and per-request LLM token cost.

Merge both reports into a single ranked fix list (**Blocker -> Major -> Polish**) before showing the user.
