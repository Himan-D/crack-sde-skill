# SDE & Agentic AI Interview Cheat Sheet

Quick-reference numbers, formulas, and pattern triggers for live mock interviews and crunch prep.

## 1. Back-of-the-Envelope Latency & Scale Numbers
- **L1 cache ref:** ~1 ns | **RAM ref:** ~100 ns | **SSD random read:** ~100 µs
- **Same-DC network round trip:** ~0.5 ms | **Cross-region (US East <-> West):** ~60–80 ms | **Global (US <-> EU/Asia):** ~150–250 ms
- **1 day =** `86,400` sec (`~10^5` sec). **1M req/day** ≈ `12 QPS` avg (~`35–60 QPS` peak). **100M req/day** ≈ `1,200 QPS` avg (~`3.5k–6k QPS` peak).
- **Single Postgres / MySQL primary:** ~5k–20k simple reads/sec, ~1k–5k writes/sec (hardware/index dependent).
- **Single Redis node:** ~100k+ ops/sec (in-memory, single-threaded command loop).

## 2. LLM & Agentic AI Math
- **Token rule of thumb:** `1 token` ≈ `4 chars` ≈ `0.75 words` (`1,000 tokens` ≈ `750 words`).
- **Per-request cost:** `(input_tokens × input_price + output_tokens × output_price)` — watch multi-turn agent loops where full history is re-sent each step (`O(T^2)` token growth without compaction/caching!).
- **Agent Latency:** `TTFT + (output_tokens / TPOT)` per LLM step × `N` sequential tool-use turns. Use parallel tool calls + prompt caching + smaller router models to cut p95.
- **Non-negotiable agent guardrails:** max turn budget, per-request token/cost cap, idempotency keys on side-effect tools, and human-in-the-loop approval for destructive writes.

## 3. DSA Pattern Triggers (Input -> Pattern)
| Signal in Problem | Likely Pattern |
|---|---|
| Contiguous subarray / substring + min/max/sum | **Sliding Window** or **Prefix Sum + HashMap** |
| Sorted array / pairs / palindrome | **Two Pointers** or **Binary Search** |
| "Next greater/smaller", histogram, parentheses | **Monotonic Stack** |
| Top K, K-th smallest, merge K sorted lists | **Heap (Priority Queue)** |
| Shortest path (unweighted) / level-order | **BFS** |
| Connected components, cycle detection, dynamic grouping | **Union-Find (DSU)** or **DFS** |
| Dependencies / ordering with prerequisites | **Topological Sort (Kahn's BFS)** |
| Optimal substructure + overlapping subproblems / "count ways" | **Dynamic Programming** |
| Prefix matching / autocomplete / dictionary search | **Trie** |
| Non-overlapping intervals / scheduling | **Sort by end/start + Greedy** |
