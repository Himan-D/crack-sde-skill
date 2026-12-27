# Production Coding & Concurrency Patterns

Bug-free, interview-ready invariants for the 8 most-tested coding and LLD primitives.

---

## 1. Binary Search (Lower Bound — Zero Off-By-One)
```python
def lower_bound(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums)  # invariant: answer in [lo, hi]
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo  # first index where nums[i] >= target
```

## 2. Variable Sliding Window (Longest Valid Subarray)
```python
def longest_window(nums: list[int], k: int) -> int:
    left = curr = best = 0
    for right, val in enumerate(nums):
        curr += val
        while curr > k:  # shrink until invariant holds
            curr -= nums[left]
            left += 1
        best = max(best, right - left + 1)
    return best
```

## 3. Monotonic Stack (Next Greater Element)
```python
def next_greater(nums: list[int]) -> list[int]:
    res = [-1] * len(nums)
    stack: list[int] = []  # stores indices with decreasing values
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            res[stack.pop()] = x
        stack.append(i)
    return res
```

## 4. Topological Sort (Kahn's BFS + Cycle Detection)
```python
from collections import deque

def topo_sort(n: int, edges: list[tuple[int, int]]) -> list[int]:
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else []  # empty => cycle
```

## 5. Union-Find / DSU (Path Compression + Union by Size)
```python
class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True
```

## 6. Thread-Safe Token Bucket Rate Limiter (Injectable Clock)
```python
import threading, time

class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float, clock=time.monotonic):
        self.cap = capacity
        self.rate = refill_per_sec
        self.tokens = capacity
        self.clock = clock
        self.last = clock()
        self.lock = threading.Lock()

    def allow(self, cost: float = 1.0) -> bool:
        with self.lock:
            now = self.clock()
            self.tokens = min(self.cap, self.tokens + (now - self.last) * self.rate)
            self.last = now
            if self.tokens >= cost:
                self.tokens -= cost
                return True
            return False
```

## 7. O(1) LRU Cache (`OrderedDict`)
```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)
```

## 8. Retry with Exponential Backoff + Full Jitter
```python
import random, time

def retry_with_jitter(fn, retries: int = 4, base: float = 0.1, cap: float = 5.0):
    for attempt in range(retries):
        try:
            return fn()
        except Exception:
            if attempt == retries - 1:
                raise
            sleep_s = random.uniform(0, min(cap, base * (2 ** attempt)))
            time.sleep(sleep_s)
```
