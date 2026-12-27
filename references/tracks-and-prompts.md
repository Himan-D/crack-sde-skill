# Role Tracks & Copy-Paste Swarm Prompts

## Role-Weighted Tracks

| Track | Primary Domains (`P0` First) | Typical Loop Focus |
|---|---|---|
| **New Grad / SDE-1** | Algorithms (2), Data Structures (4), Coding (9), LLD (6), Databases (5) | 2× DSA + 1× LLD/OOD + Behavioral |
| **Backend / SDE-2** | Databases (5), System Design (13), Architecture (12), LLD (6), Observability (14), Security (11), DSA (2, 4) | 2× DSA + 1× System Design + 1× Deep Dive |
| **AI / Agentic Engineer** | Agentic AI & LLM Engineering (1), System Design (13), Observability/Evals (14), Databases (5), DSA (2, 4) | Agentic System Design + Evals/Guardrails + RAG/Memory + Coding |
| **Senior / Staff** | System Design (13), Architecture (12), Agentic AI (1), Cloud/Infra (3), Security (11), Reliability (14) | Multi-region scale, cost/latency math, failure modes, org trade-offs |

Generate a sprint checklist anytime via:
```bash
python3 scripts/prep.py plan --role ai-engineer --days 14 --out sde-prep-progress.md
```

---

## Copy-Paste Swarm Prompts

### 1. Full-Loop Panel Mock (Agentic AI / Backend)
> "Use `crack-sde` in **Swarm Panel Mode**. Spawn `interviewer`, `bar-raiser`, and `shadow-grader` for a 45-minute Senior AI Engineer System Design interview. Start with Phase 1 and wait for my answer."

### 2. 48-Hour Crunch Swarm (Parallel Domain Cram)
> "Use `crack-sde` in **Parallel Domain Cram Mode**. Fan out 3 workers across Databases, System Design, and Agentic AI (`P0` topics only). Return a unified 48-hour cheat sheet with trade-offs, failure modes, and 2 follow-up traps per topic."

### 3. Adversarial Code / Design Roast
> "Use `crack-sde` in **Adversarial Review Mode**. Spawn `edge-case-breaker` and `complexity-cost-auditor` in parallel on the solution below. Rank issues Blocker -> Major -> Polish."
