from collections import defaultdict, deque
from math import isqrt

from utils import day_input

graph: defaultdict[str, set[str]] = defaultdict(set)
for line in day_input(year=2026, day=6).splitlines():
    label, adjs = line.split("-")
    for adj in adjs.split(","):
        graph[label].add(adj)
        graph[adj].add(label)

nodes = sorted(graph)
N = len(nodes)

# assert some assumptions about our data

# Assumption 1: It's a perfect square
assert isqrt(N) * isqrt(N) == N

S = isqrt(N)
E = sum(1 for V in graph.values() for v in V) // 2

# Assumption 2: It's fully connected/specified. In a fully connected 2D grid, there should be 2*S*(S-1) edges (fencepost formula)
assert E == 2 * S * (S - 1)


# With these assumptions, we know which nodes are at the corner of the grid: the nodes w/ exactly 2 edges
# E.g. in this
# c--x--c
# |  |  |
# c--x--x
# |  |  |
# c--x--c


# If we start a BFS from each corner and measure the path length, the middle point will be the point w/ the greatest distance


def p1():
    corners = {n for n in nodes if len(graph[n]) == 2}
    distances = {c: 0 for c in corners}
    Q = deque([(c, 0) for c in corners])
    while Q:
        u, dist = Q.popleft()
        for next_u in graph[u]:
            if next_u in distances:
                continue
            Q.append((next_u, dist + 1))
            distances[next_u] = dist + 1
    return max(distances.items(), key=lambda e: e[1])[0]


print("p1", p1())
