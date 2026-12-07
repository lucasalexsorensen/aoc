import sys
from collections import Counter
from math import ceil, sqrt

from ortools.sat.python import cp_model

from utils import file_path

neighbors = {
    int(line.split("-")[0]): set(int(nb) for nb in line.split("-")[1].split(","))
    for line in file_path(year=2026, day=6).read_text().splitlines()
}
labels = neighbors.keys() | set.union(*neighbors.values())
N = len(labels)
S = ceil(sqrt(N))

print(Counter(map(len, neighbors.values())))
sys.exit(0)

model = cp_model.CpModel()

pos = {a: model.new_int_var(0, S * S - 1, f"pos_{a}") for a in labels}
model.add_all_different(list(pos.values()))


def flat_to_grid(i: int) -> tuple[int, int]:
    return i // S, i % S


def grid_to_flat(r: int, c: int) -> int:
    return r * S + c


adjacent = [
    (grid_to_flat(r, c), grid_to_flat(r + dr, c + dc))
    for r in range(S)
    for c in range(S)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if 0 <= r + dr < S and 0 <= c + dc < S
]

edges = {tuple(sorted((a, b))) for a in labels for b in neighbors.get(a, [])}

for a, b in edges:
    model.add_allowed_assignments([pos[a], pos[b]], adjacent)

solver = cp_model.CpSolver()
status = solver.solve(model)


grid = [[None] * S for _ in range(S)]
for a in labels:
    r, c = flat_to_grid(solver.value(pos[a]))
    grid[r][c] = a
print(grid)
