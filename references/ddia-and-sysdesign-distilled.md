# Distilled System Design & Data-Intensive Principles

High-signal chapter-to-interview map distilling core mental models from *Designing Data-Intensive Applications* (Kleppmann) and *System Design Interview* (Alex Xu) for **Mode 2 (Mock)**, **Mode 3 (Drill)**, and **Mode 5 (Swarm)**.

---

## Part 1: DDIA Mental Models -> Interview Topics

| DDIA Chapter | Core Interview Concepts | High-Value Bar-Raiser Questions |
|---|---|---|
| **Ch. 1: Reliable, Scalable, Maintainable** | Percentiles (`p95`/`p99`) vs. mean, tail-latency amplification, fan-out load | *"Why does p99 blow up in fan-out services, and how do hedged requests help?"* |
| **Ch. 3: Storage & Retrieval** | B-Trees (read-optimized, in-place update) vs. LSM-Trees (write-optimized, SSTables, compaction), Bloom filters | *"When does write amplification on LSM compaction hurt p99 read latency?"* |
| **Ch. 5: Replication** | Single-leader (read-after-write, monotonic reads), multi-leader (write conflicts), leaderless (quorums `W + R > N`, sloppy quorums) | *"Your follower lag is 2s—how do you guarantee read-your-own-writes without pinning all reads to primary?"* |
| **Ch. 6: Partitioning** | Key-range vs. hash partitioning, hot-key salting, secondary indexes (local vs. global) | *"How do you split a celebrity hot key without breaking range queries?"* |
| **Ch. 7: Transactions** | Read Committed, Snapshot Isolation (MVCC), Write Skew, Serializable (2PL vs. SSI) | *"Give a concrete example of Write Skew that Snapshot Isolation misses."* |
| **Ch. 8: Distributed Trouble** | Unreliable clocks (NTP jumps vs. monotonic), GC/VM pauses, fencing tokens for leases | *"A worker pauses for 15s during GC after its lock expires—how do fencing tokens stop data corruption?"* |
| **Ch. 9: Consensus** | Linearizability vs. Serializability, Lamport timestamps, Total Order Broadcast, Raft/Paxos | *"Why can't you just use `SELECT MAX(id)+1` or wall-clock timestamps for global ordering?"* |
| **Ch. 11–12: Stream & Batch** | Event sourcing, CDC (Change Data Capture), log compaction, idempotency, outbox pattern | *"How do you atomically update Postgres AND publish to Kafka without 2PC?"* |

---

## Part 2: Classic System Design Blueprints (Alex Xu Pattern Map)

Use this lookup during **System Design** mocks to verify candidates cover the non-obvious bottlenecks:

| Problem Archetype | Critical Building Blocks | Non-Obvious Bottleneck to Probe |
|---|---|---|
| **Rate Limiter** | Token Bucket / Sliding Window Counter in Redis (Lua script for atomicity) | Race conditions on read-then-write; fail-open vs. fail-closed on Redis outage |
| **Consistent Hashing** | Hash ring + virtual nodes (`vnodes`) to balance shard variance | Cascading rebalance / hot-spot shift when a node dies |
| **Unique ID Generator** | Snowflake (41b timestamp + 10b machine + 12b seq) | Clock rollback handling + worker ID coordination |
| **URL Shortener** | Base62 + pre-generated key service or hash+collision retry + cache | 301 (browser-cached, breaks analytics) vs. 302 (hits server) |
| **News Feed / Timeline** | Hybrid fan-out: push-on-write for normal users, pull-on-read for celebrities | Fan-out storm on celebrity posts + ranking cache invalidation |
| **Chat / Messaging** | WebSocket gateway + presence heartbeat + per-chat sequence IDs | Offline push fallback + out-of-order message sync across devices |
| **Search Autocomplete** | Trie with top-K cached at each node + offline log-aggregation rebuild | Hot-prefix write contention; separating query path from offline trie build |
| **Distributed Cache** | Cache-aside + TTL jitter + singleflight / request coalescing | Cache stampede (thundering herd), penetration (Bloom filter), and avalanche |
