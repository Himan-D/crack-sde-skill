# Company-Calibrated Interview Loops

Adapt `crack-sde` questioning, grading bar, and follow-up traps to the target company archetype:

## 1. Frontier AI / Agentic Startups (Anthropic, OpenAI, Cursor, Perplexity, xAI)
- **Coding:** Practical data structures, async concurrency, streaming/chunking, rate limiters, tree/AST/graph traversal, clean API design. Less esoteric competitive-programming tricks; high emphasis on bug-free execution & edge cases.
- **System & Agentic Design (Domain 1 + 13):**
  - Core loop: deterministic workflow vs. autonomous agent, turn budgets, stop conditions, human-in-the-loop approvals.
  - Math required: tokens/sec, context-window cost, KV-cache / prompt caching hit rate, p95 TTFT & end-to-end latency.
  - Evals: golden datasets, trajectory assertions, LLM-as-judge calibration, regression gates.
- **Bar-Raiser Traps:** *"Your tool-calling agent loops infinitely on a 429 rate limit and burns $400/hr — how do you bound and recover it?"*

## 2. Big Tech / Hyperscalers (Google, Meta, Amazon, Microsoft, Uber)
- **Coding (Domains 2, 4, 9):** Strict optimal time/space Big-O, zero hints after clarification, manual dry-run on empty/skewed/duplicate inputs.
- **System Design (Domains 12, 13, 5):** High-QPS read/write ratios, sharding/consistent hashing, hot-key mitigation, replication lag, idempotency, multi-region failover.
- **LLD / OOD (Domain 6):** Extensible interfaces, SOLID, thread-safety, clean state machines.
- **Bar-Raiser Traps:** *"A celebrity user triggers 500k reads/sec on one shard — what melts first and how do you shed load?"*

## 3. High-Growth Product & Infra Startups (Stripe, Datadog, Linear, Vercel, Cloudflare)
- **Coding & Debugging:** Real-world debugging, state machines, log/metric parsing, retry/backoff with jitter, webhook/event-bus ordering.
- **Backend & Reliability (Domains 3, 5, 11, 14):** Postgres indexing & locks, ACID isolation anomalies, auth (OAuth2/JWT/RBAC), observability (traces/SLOs/alerting), zero-downtime migrations.
- **Bar-Raiser Traps:** *"Your Postgres migration just locked the `orders` table for 90 seconds in prod — how should you have rolled it out?"*
