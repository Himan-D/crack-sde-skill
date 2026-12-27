# Mock Interview Rubrics & Probing Guide

## The 0–4 Interview Readiness Scale

Before marking any topic complete, evaluate the candidate against this scale:

| Score | Level | Meaning |
|---:|---|---|
| **0** | Unfamiliar | Never heard of it or cannot recall the core idea |
| **1** | Recognize | Knows the buzzword, cannot explain how it works |
| **2** | Guided | Can explain with notes or hints, struggles under probing |
| **3** | Interview-Ready | Explains clearly in 1–2 min and applies unaided (**Target for all P0**) |
| **4** | Senior Defense | Defends trade-offs, failure modes, cost/latency math, and edge cases |

## 6-Point Topic Mastery Checklist

1. Explain the core idea without notes in 1–2 minutes.
2. Name a realistic use case and when **not** to use it.
3. Compare alternatives (time, memory, cost, latency, operational complexity).
4. Describe edge cases, failure modes, and mitigations.
5. Implement it, solve a related problem, or diagram it.
6. Handle follow-up questions and communicate uncertainty clearly.

---

## Interview Loop Protocols

### A. Coding & DSA Mock (45 min simulation)
1. **Prompt**: Present a problem without naming the pattern (e.g., don't say "Use Sliding Window").
2. **Clarify**: Wait for the candidate to ask about input size, constraints, duplicates, negative numbers, or edge cases.
3. **Approach**: Require brute-force complexity first, then optimal time/space before coding.
4. **Code**: Review for off-by-one errors, mutating inputs, and readability.
5. **Test**: Force a manual dry-run on a tricky edge case (empty, single element, skewed, overflow).

### B. System Design Mock (45 min simulation)
1. **Scope**: Force functional + non-functional requirements (DAU, QPS, read/write ratio, p95 latency, consistency).
2. **High-Level**: Ask for APIs, data model, and core components.
3. **Deep Dive**: Pick 2 bottlenecks (hot keys, fan-out, distributed locks, backpressure, cache invalidation) and probe hard.
4. **Failure Modes**: Ask "What happens if Redis / primary DB / worker queue dies mid-request?"

### C. Agentic AI & LLM System Design Mock (45 min simulation)
1. **Autonomy Check**: Ask why a deterministic workflow isn't enough vs. an autonomous loop.
2. **Economics & Latency**: Force back-of-the-envelope math for throughput, per-request token cost, and p95 latency.
3. **Safety & Reliability**: Probe stop conditions, turn budgets, human-in-the-loop approvals on write tools, and durable state recovery.
4. **Evaluation**: Ask how they'd test trajectory correctness, golden datasets, and LLM-as-judge calibration.

---

## Post-Mock Scorecard Template

```markdown
### Mock Interview Scorecard — [Topic / Domain]
- **Problem Framing & Clarifications:** X / 4
- **Core Design / Correctness:** X / 4
- **Trade-offs, Scale & Edge Cases:** X / 4
- **Communication & Structure:** X / 4
- **Overall Signal:** [Strong Hire / Hire / Lean Hire / No Hire]

**What went well:**
- ...

**Gaps to fix next (from Roadmap):**
- [ ] `[P0]` <Exact topic name>
- [ ] `[P0]` <Exact topic name>
```
