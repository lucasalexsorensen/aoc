from collections import defaultdict
from itertools import product

from utils import day_input

lines = day_input(year=2026, day=9).splitlines()
grid: defaultdict[complex, str] = defaultdict(lambda: "#") | {
    complex(r, c): char for r, line in enumerate(lines) for c, char in enumerate(line)
}

R = len(lines)
C = len(lines[0])

UP = -1
DOWN = +1
LEFT = -1j
RIGHT = +1j

edges_by_piece = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}

pieces_by_edge = defaultdict(set)
for piece, edges in edges_by_piece.items():
    for edge in edges:
        pieces_by_edge[edge].add(piece)

while True:
    modified = False
    for r, c in product(range(R), range(C)):
        p = complex(r, c)
        if grid[p] != ".":
            continue
        possible = []
        for piece, edges in edges_by_piece.items():
            if piece == ".":
                continue
            # How to determine if c can be a piece
            #   u
            # l c r
            #   d
            # To check if c can be assigned to "L":
            # look up edges_by_piece["L"] -> UP,RIGHT
            # For each of UP,RIGHT,LEFT,DOWN:
            # * u is a tile with DOWN in its edges (DOWN in edges_by_piece[u+UP])
            # * r is a tile with LEFT in its edges (LEFT in edges_by_piece[c+RIGHT])
            # * l is a tile without RIGHT in its edges (RIGHT not in edges_by_piece[c+LEFT])
            # * d is a tile without UP in its edges (UP not in edges_by_piece[c+DOWN])

            dirs = {UP, LEFT, RIGHT, DOWN}
            if all(
                (-e in edges_by_piece.get(grid[p + e], {})) or grid[p + e] == "."
                for e in edges
            ) and all(
                (-e not in edges_by_piece.get(grid[p + e], {})) or grid[p + e] == "."
                for e in (dirs - edges)
            ):
                possible.append(piece)

        if len(possible) == 1:
            grid[p] = possible[0]
            modified = True

    if not modified:
        break

cost = defaultdict(int) | {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
print(
    "p1",
    sum(
        (1 + r + 1000 * c) * cost[grid[complex(r, c)]]
        for r, c in product(range(R), range(C))
    ),
)
