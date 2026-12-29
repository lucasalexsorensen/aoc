import sys
from collections import defaultdict, deque
from functools import cache, lru_cache
from math import ceil, sqrt
from time import perf_counter

from utils import day_input

sys.setrecursionlimit(5000)

graph = defaultdict(set)

ctr = 0
for line in day_input(year=2026, day=6).splitlines():
    label, adjs = line.split("-")
    for adj in adjs.split(","):
        ctr += 1
        graph[label].add(adj)
        graph[adj].add(label)

print("ctr", ctr)
labels = sorted(graph)
N = len(labels)
S = ceil(sqrt(N))

assert N == S * S

print(N, S)

label_to_bit = {label: 1 << i for i, label in enumerate(labels)}

bit_to_label = {bit: label for label, bit in label_to_bit.items()}

ALL = (1 << N) - 1

graph_bits = {
    label_to_bit[label]: sum(label_to_bit[adj] for adj in adjs)
    for label, adjs in graph.items()
}


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def singleton(mask: int) -> bool:
    return mask != 0 and mask & (mask - 1) == 0


UP = -1
DOWN = 1
LEFT = -1j
RIGHT = 1j

positions = [complex(r, c) for r in range(S) for c in range(S)]


@cache
def neighbours(p: complex) -> tuple[complex, ...]:
    return tuple(
        p + d
        for d in (UP, DOWN, LEFT, RIGHT)
        if 0 <= (p + d).real < S and 0 <= (p + d).imag < S
    )


@lru_cache(maxsize=100_000)
def allowed_neighbours(mask: int) -> int:
    allowed = 0

    for bit in bits(mask):
        allowed |= graph_bits[bit]

        if allowed == ALL:
            break

    return allowed


# SOLVER STATE

domains = {p: ALL for p in positions}
trail = []

calls = 0
failures = 0
propagations = 0
domain_updates = 0
max_depth = 0
start = perf_counter()


def update_domain(p, new):
    global domain_updates

    old = domains[p]

    if old != new:
        trail.append((p, old))
        domains[p] = new
        domain_updates += 1


def undo(checkpoint):
    while len(trail) > checkpoint:
        p, old = trail.pop()
        domains[p] = old


def propagate(pos, val) -> bool:
    global propagations

    Q = deque()
    queued = set()
    processed_singletons = set()

    def enqueue(p):
        if p not in queued:
            Q.append(p)
            queued.add(p)

    def restrict(p, mask):
        old = domains[p]
        new = old & mask

        if not new:
            return False

        if new != old:
            update_domain(p, new)
            enqueue(p)

        return True

    if not restrict(pos, val):
        return False

    enqueue(pos)

    while Q:
        p = Q.popleft()
        queued.remove(p)

        propagations += 1
        mask = domains[p]

        # GLOBAL UNIQUENESS + SINGLETON PROPAGATION
        if singleton(mask) and p not in processed_singletons:
            processed_singletons.add(p)

            for other in positions:
                if other == p:
                    continue

                if domains[other] & mask:
                    if not restrict(other, ~mask):
                        return False

        # ADJACENCY PROPAGATION
        allowed = allowed_neighbours(mask)

        for n in neighbours(p):
            if not restrict(n, allowed):
                return False

    return True


def select_position():
    """MRV with degree heuristic as tie-breaker."""
    best = None
    best_key = (N + 1, 0)

    for p in positions:
        size = domains[p].bit_count()

        if size == 1:
            continue

        degree = sum(not singleton(domains[n]) for n in neighbours(p))

        key = (size, -degree)

        if key < best_key:
            best = p
            best_key = key

    return best


def order_values(p):
    """Least constraining value first."""

    def score(val):
        allowed = graph_bits[val]

        return sum((domains[n] & allowed).bit_count() for n in neighbours(p))

    return sorted(
        bits(domains[p]),
        key=score,
        reverse=True,
    )


def backtrack():
    global calls, failures, max_depth

    calls += 1

    # Instrumentation
    depth = sum(singleton(mask) for mask in domains.values())

    if depth > max_depth:
        max_depth = depth

        print(
            f"depth={depth}/{N} "
            f"calls={calls:,} "
            f"failures={failures:,} "
            f"time={perf_counter() - start:.2f}s"
        )

    if calls % 10_000 == 0:
        print(
            f"calls={calls:,} "
            f"failures={failures:,} "
            f"depth={depth} "
            f"max_depth={max_depth} "
            f"propagations={propagations:,} "
            f"updates={domain_updates:,} "
            f"time={perf_counter() - start:.2f}s"
        )

    pos = select_position()

    # Every domain is a singleton
    if pos is None:
        return domains.copy()

    for val in order_values(pos):
        checkpoint = len(trail)

        if propagate(pos, val):
            result = backtrack()

            if result is not None:
                return result

        failures += 1
        undo(checkpoint)

    return None


result = backtrack()

print(f"Time: {perf_counter() - start:.3f}s")
print(f"Calls: {calls:,}")
print(f"Failures: {failures:,}")
print(f"Propagations: {propagations:,}")
print(f"Domain updates: {domain_updates:,}")
print(f"Max depth: {max_depth}/{N}")
print(allowed_neighbours.cache_info())

if result is not None:
    p1 = {p: bit_to_label[mask] for p, mask in result.items()}

    # Validate solution
    assert len(set(p1.values())) == N

    assert all(p1[n] in graph[val] for p, val in p1.items() for n in neighbours(p))

    print("p1", p1)
    print("center", p1[complex(S // 2, S // 2)])
else:
    print("No solution")
