from collections import defaultdict, deque
from itertools import permutations
from math import prod

from utils import day_input

raw_grids = day_input(year=2026, day=10).split("\n\n")


dirs = {"U": -1, "D": 1, "L": -1j, "R": 1j}


def solve(raw_grid: str) -> int:
    grid = defaultdict(lambda: "#") | {
        complex(r, c): char
        for r, line in enumerate(raw_grid.splitlines())
        for c, char in enumerate(line)
    }
    robots = {k for k, v in grid.items() if v == "@"}
    shelters = {k for k, v in grid.items() if v == "S"}

    distances = {}
    for robot in robots:
        visited = set()
        Q: deque[tuple[complex, str]] = deque([(robot, "")])
        while Q:
            p, path = Q.popleft()
            if p in shelters:
                distances[robot] = len(path)
                break
            if p in visited:
                continue
            visited.add(p)
            for dir, d in dirs.items():
                if grid[p + d] != "#":
                    Q.append((p + d, path + dir))
    return sum(distances.values())


def solve_p2(raw_grid: str) -> int:
    print(raw_grid)
    grid = defaultdict(lambda: "#") | {
        complex(r, c): char
        for r, line in enumerate(raw_grid.splitlines())
        for c, char in enumerate(line)
    }
    R, C = len(raw_grid.splitlines()), len(raw_grid.splitlines()[0])
    robots = frozenset({k for k, v in grid.items() if v == "@"})
    shelters = {k for k, v in grid.items() if v == "S"}

    distance = 0
    visited = set()
    Q: deque[tuple[frozenset[complex], str]] = deque([(robots, "")])
    while Q:
        p, path = Q.popleft()
        # print(f"{p=} {path=}")
        if len(path) >= 20:
            continue
        if p == shelters:
            return len(path)
        if p in visited:
            continue
        visited.add(p)
        for _, d in dirs.items():
            next_p = set()
            for r in p:
                if grid[r + d] == "#":
                    next_p.add(r)
                else:
                    next_p.add(r + d)
            if next_p == p:
                continue
            Q.append((frozenset(next_p), path + dir))

    return distance


print(
    "p1",
    prod(solve(raw_grid) for raw_grid in raw_grids[2:3]),
)

print(
    "p2",
    prod(solve_p2(raw_grid) for raw_grid in raw_grids[2:3]),
)
