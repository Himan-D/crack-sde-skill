# Deep DDIA & System Design Engineering Playbook

Actionable architectures, SQL/code patterns, and failure-mode fixes every developer needs for both **System Design interviews** and **production engineering**.

---

## 1. Storage Engines: Choosing the Right Index

| Engine | Best For | Read Amp | Write Amp | Space Amp | Real Failure Mode |
|---|---|---|---|---|---|
| **B-Tree** (Postgres, InnoDB) | Point lookups, range scans, OLTP | Low (`O(log N)`) | High (random page writes + WAL) | Moderate (page fragmentation) | Page splits & random I/O saturation under heavy insert |
| **LSM-Tree** (RocksDB, Cassandra) | High-throughput writes, time-series | Higher (check memtable + SSTables; mitigated by Bloom filters) | Low (sequential memtable + WAL) | Lower (compaction) | Compaction stalls spike p99 read/write latency |
| **Inverted Index** (Elasticsearch) | Full-text search, BM25 | Fast token lookup | Moderate | High (postings lists) | Deep pagination (`FROM 10000`) & shard fan-out |
| **HNSW** (pgvector, Qdrant) | Approximate nearest neighbor (RAG) | Sub-linear graph traversal | High (graph edges on insert) | Very High (RAM-resident graph) | Pre-filter vs. post-filter ACLs (empty top-K or cardinality explosion) |

---

## 2. Transactions & Concurrency Anomalies (With Fixes)

| Anomaly | What Happens | Fix |
|---|---|---|
| **Lost Update** | Two txns read `bal=100`, both add `10`, write `110` instead of `120` | Atomic `UPDATE accounts SET bal = bal + 10`, `SELECT ... FOR UPDATE`, or Optimistic CAS (`WHERE version = ?`) |
| **Write Skew** (Snapshot Isolation misses this!) | Two doctors on-call both check `count(on_call) >= 2`, both mark themselves off-call -> `0` on-call | `SERIALIZABLE` (SSI) or explicit lock on a shared parent row (`SELECT ... FOR UPDATE` on shift row) |
| **Phantom Read** | `SELECT ... WHERE status='PENDING'` returns 0 rows, another txn inserts one | Predicate / range locks (gap locks in InnoDB) or `SERIALIZABLE` |

---

## 3. Replication & Consistency Patterns

- **Read-Your-Own-Writes (without pinning everything to Primary):**
  - Route reads for the user's *own* profile/recent write to primary for `T` seconds (or pass a `write_lsn` token from client and have replica wait until `replay_lsn >= write_lsn`).
- **Leaderless Quorums (`N` replicas, `W` write acks, `R` read acks):**
  - Strong overlap requires `W + R > N` (e.g., `N=3, W=2, R=2`).
  - *Trap:* Sloppy quorums (`hinted handoff`) break `W + R > N` during network partitions—use read-repair + anti-entropy (Merkle trees) to converge.

---

## 4. Distributed Locks & Fencing Tokens (Stop Split-Brain Writes)

```text
Client 1 acquires lock (token=33) ──► GC pause 15s (lease expires!)
Client 2 acquires lock (token=34) ──► writes to Storage (last_token=34)
Client 1 wakes up, tries write(token=33) ──► Storage REJECTS (33 < 34)!
```
- **Rule:** Never rely on a client's local timer (`TTL`) alone for correctness. The **storage layer** must enforce monotonically increasing fencing tokens.

---

## 5. Outbox Pattern + Idempotent Consumer (Postgres + Kafka Without 2PC)

1. **In one local DB transaction:** `INSERT INTO orders ...` + `INSERT INTO outbox (id, payload, published=false) ...`
2. **Relay / CDC (Debezium or poller):** Reads `outbox`, publishes to Kafka, marks `published=true` (at-least-once).
3. **Consumer:** `INSERT INTO processed_events (event_id) VALUES (?) ON CONFLICT DO NOTHING` inside the consumer's DB transaction before applying side effects (exactly-once effect).

---

## 6. Cache Failure Modes & Mitigations

- **Cache Stampede (Thundering Herd):** Hot key expires -> 10k requests hit DB at once.
  - *Fix:* **Singleflight / request coalescing** (1 in-flight DB fetch per key) + **TTL jitter** (`ttl + rand(0, 15%)`).
- **Cache Penetration:** Requests for non-existent IDs (`id=-1`) bypass cache and hammer DB.
  - *Fix:* Cache negative/null results with short TTL + **Bloom filter** in front of cache.
- **Cache Avalanche:** Entire cache restarts or expires together.
  - *Fix:* Staggered TTLs, circuit breaker + stale-while-revalidate fallback.

---

## 7. Classic System Design Bottlenecks (Quick Reference)

- **Rate Limiter:** Atomic Redis Lua script (Token Bucket or Sliding Window Counter). Always decide **fail-open** (availability) vs. **fail-closed** (security/billing) if Redis dies.
- **Consistent Hashing:** Use **virtual nodes (`100–200 vnodes/server`)** so dead nodes distribute load evenly instead of overloading the next clockwise neighbor.
- **News Feed Fan-Out:** **Push-on-write** for normal users (`< 10k` followers); **Pull-on-read** for celebrities (`> 100k` followers) merged at read time.
- **Idempotency Keys:** Client generates UUID per logical action; server stores `(key, request_hash, response_body, status)` with `24h` TTL; return cached response on retry, `409 Conflict` if in-flight, `422` if payload hash differs.
