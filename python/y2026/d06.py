from collections import defaultdict, deque

from utils import file_path

graph = defaultdict(set)
for line in file_path(year=2026, day=6).read_text().splitlines():
    label, adjs = line.split("-")
    for adj in adjs.split(","):
        graph[label].add(adj)
        graph[adj].add(label)

boundary = {a for a, neighbors in graph.items() if len(neighbors) == 2}


q = None
Q = deque(boundary)
seen = set(boundary)
while Q:
    q = Q.popleft()
    for n in graph[q]:
        if n not in seen:
            Q.append(n)
            seen.add(n)
print("p1", q)
