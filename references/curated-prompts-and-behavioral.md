# Curated Technical Prompts & Behavioral STAR Bank

Use this bank during **Mode 2 (Mock Interview)** and **Mode 5 (Swarm Panel)** so every session uses concrete, calibrated prompts with hidden constraints and bar-raiser traps rather than generic questions.

---

## Part 1: Behavioral & Engineering Leadership (6-Category STAR Bank)

**Interviewer Rules:** Enforce **STAR** pacing (**S/T** 15%, **A** 60%, **R + Reflection** 25%). Reject vague `"we"` answers—force `"what did YOU specifically decide or build?"`. Require concrete metrics or observable outcomes.

| Category | Core Prompt | Bar-Raiser Probing Follow-Ups | Red Flag |
|---|---|---|---|
| **1. Ownership & Bias for Action** | Tell me about a time you solved an important problem outside your assigned scope. | Why wasn't anyone else fixing it? What did you drop to make time? How did you prevent it from recurring? | Waited for permission; no measurable impact |
| **2. Conflict & Disagree/Commit** | Describe a strong technical disagreement with a senior peer or manager. | What data did you bring? What would have changed your mind? How did you execute once the call went against you? | Passive-aggressive compliance; "I was right" without empathy |
| **3. Failure, Outage & Postmortem** | Walk me through your worst production bug, outage, or missed launch. | How fast did you detect it? What was the root cause vs. trigger? What systemic guardrail (not "be more careful") shipped after? | Blames QA/infra/teammates; hides personal mistake |
| **4. Ambiguity & Scoping** | Tell me about a project with unclear requirements and a tight deadline. | How did you define "good enough" for v1? What did you explicitly cut, and who did you align with first? | Built in isolation; over-engineered before validating |
| **5. Trade-offs & Tech Debt** | Describe a time you chose a pragmatic shortcut—or pushed back to pay down debt. | What was the quantified cost of the debt? How did you bound the blast radius of the shortcut? Did you ever pay it back? | Dogmatic perfectionism or reckless "ship and forget" |
| **6. Influence & Mentorship** | Tell me about raising the bar for a team, mentoring someone, or driving cross-team alignment. | How did you handle resistance from another team? What changed in their behavior or metrics 3 months later? | Confuses authority/PR nitpicking with influence |

---

## Part 2: 12 Battle-Tested Technical Prompts

**Rule:** Give only the **Prompt** first. Reveal **Hidden Constraints** only when the candidate asks clarifying questions (or dock Problem Framing if they don't). Drop the **Bar-Raiser Trap** in the final 10–15 minutes.

### A. Coding & DSA (3 Prompts)

1. **Time-Series KV Store with TTL & Point-in-Time Reads**
   - *Prompt:* Design an in-memory KV store supporting `set(k, v, ttl)`, `get(k, ts)`, and `delete(k)` with historical reads.
   - *Hidden Constraints:* 100k writes/sec; expired keys must not leak memory; timestamps may arrive slightly out of order; no global `O(N)` scan on reads.
   - *Bar-Raiser Trap:* What happens if 80% of writes hit one hot key with 10M versions—how do you bound `get(k, ts)` and GC without pausing readers?

2. **DAG Task Scheduler with Cooldown & Priorities**
   - *Prompt:* Given tasks with dependencies, per-task cooldowns, and priority weights, compute the minimum execution ticks on `K` workers.
   - *Hidden Constraints:* Cycles are possible (must reject fast); dynamic task injection mid-run; ties broken by oldest ready task to prevent starvation.
   - *Bar-Raiser Trap:* Prove why your greedy priority choice is optimal—or construct a counterexample where longest-path-first beats highest-priority-first.

3. **Streaming Top-K Heavy Hitters**
   - *Prompt:* Track the top `K` most frequent items over a sliding 5-minute window from an unbounded event stream.
   - *Hidden Constraints:* Strict 64 MB RAM cap; 1M events/sec; heavy Zipfian skew; exact counts aren't required if error bounds are explicit.
   - *Bar-Raiser Trap:* How does Count-Min Sketch + Min-Heap fail on sliding-window expiration, and how do you fix it without storing every raw event?

### B. Low-Level Design / OOD (3 Prompts)

4. **Multi-Tenant Rate Limiter Library**
   - *Prompt:* Design an embeddable rate limiter SDK supporting Token Bucket and Sliding Window Log per `(tenant, endpoint)`.
   - *Hidden Constraints:* Thread-safe under 64 concurrent threads; injectable clock for deterministic unit tests; zero heap allocation on the hot path if possible.
   - *Bar-Raiser Trap:* A coarse mutex per tenant stalls under burst traffic—how do you shard or use CAS/atomics, and how do you evict idle tenants safely?

5. **In-Memory Pub/Sub Bus with Backpressure & DLQ**
   - *Prompt:* Build an in-process event bus supporting topic wildcards, ordered delivery per partition key, and dead-letter queues.
   - *Hidden Constraints:* Slow subscribers must not OOM the publisher; retries with exponential backoff; clean shutdown draining in-flight events.
   - *Bar-Raiser Trap:* If a subscriber panics or blocks indefinitely on a sync callback, how do you isolate blast radius without breaking per-key ordering?

6. **Dynamic Feature Flag & Experimentation SDK**
   - *Prompt:* Design a client SDK evaluating boolean/multivariate flags with percentage rollouts and user-attribute targeting.
   - *Hidden Constraints:* Sub-millisecond local evaluation; atomic config hot-reload; deterministic bucketing across restarts; safe fallback on corrupt payload.
   - *Bar-Raiser Trap:* How do you prevent a user from flipping buckets when the rollout percentage increases from 10% to 25%—and how do you salt across experiments?

### C. System Design (3 Prompts)

7. **Distributed Job Scheduler (100k jobs/sec)**
   - *Prompt:* Design a multi-tenant scheduler for one-off delayed jobs and cron schedules with at-least-once execution.
   - *Hidden Constraints:* 99.9% of jobs fire within 500ms of target time; thundering herd at `:00` top-of-minute; workers crash mid-job; duplicate triggers must be safe.
   - *Bar-Raiser Trap:* Your DB-backed polling loop melts at `:00`—how do you partition time-buckets, renew leases, and handle a split-brain worker finishing after lease expiry?

8. **Real-Time Notification & Fan-Out Engine**
   - *Prompt:* Design a notification service (push, email, SMS) supporting 50M DAU and creator broadcasts to 20M followers.
   - *Hidden Constraints:* Per-user channel preferences & quiet hours; strict provider rate limits (APNs/Twilio); no duplicate alerts on retry.
   - *Bar-Raiser Trap:* A celebrity posts while 30% of followers are in quiet hours—compare push vs. pull fan-out, and show how you prevent starving transactional OTPs.

9. **Multi-Region Idempotent Payment Ledger**
   - *Prompt:* Design a double-entry payment ledger handling 10k TPS across 2 active regions with zero lost or double-charged transactions.
   - *Hidden Constraints:* Client retries with network timeouts; strict auditability (append-only); regional primary failover within 30s.
   - *Bar-Raiser Trap:* Two concurrent requests hit different regions with the same idempotency key—walk through locking, outbox pattern, and reconciliation on partition.

### D. Agentic AI & LLM Engineering (3 Prompts)

10. **Enterprise RAG with ACLs & Verifiable Citations**
    - *Prompt:* Design a Q&A system over 50M internal docs (Slack, Drive, Jira) that enforces user permissions and cites exact sources.
    - *Hidden Constraints:* Permission changes must take effect within 60s; hybrid dense+BM25 retrieval; p95 TTFT < 1.5s; zero leaked snippets from unauthorized docs.
    - *Bar-Raiser Trap:* Post-filtering vector results leaks existence/empties top-K, while pre-filtering explodes index cardinality—how do you architect ACLs and catch fabricated citations?

11. **Durable Multi-Step Coding & Research Agent**
    - *Prompt:* Design an autonomous agent that reads repos, runs tests in a sandbox, and opens PRs over 10–30 minute runs.
    - *Hidden Constraints:* Worker containers preempted mid-trajectory; destructive tools (`git push`, DB writes) need human approval; strict $2/run token budget.
    - *Bar-Raiser Trap:* The agent gets stuck in a 12-turn lint-fix loop burning context—how do you checkpoint state, detect trajectory loops, and compact memory without losing invariants?

12. **LLM Gateway with Semantic Cache & Fallback Routing**
    - *Prompt:* Design an internal AI gateway routing 5k RPM across OpenAI, Anthropic, and self-hosted vLLM with cost controls.
    - *Hidden Constraints:* Streaming SSE support; per-team token-bucket quotas; semantic caching must never cross tenant boundaries; < 20ms gateway overhead.
    - *Bar-Raiser Trap:* Primary provider returns HTTP 200 with degraded/truncated output instead of 500—how do you detect silent quality drops, and when does semantic cache hurt accuracy?
