from collections import defaultdict

import numpy as np

from utils import day_input

lines = day_input(year=2026, day=7).splitlines()


def idx(name: str) -> int:
    return nodes.setdefault(name, len(nodes))


C = len(lines)
nodes: dict[str, int] = {}
M = defaultdict(float)
R = defaultdict(float)

for i, line in enumerate(lines):
    match line.split():
        case node, _, _, D:
            # "N is at (x,y)"
            # N = (x,y)
            x, y = map(int, D.split(","))
            n = idx(node)
            M[(i, n)] += 1
            R[(i, 0)], R[(i, 1)] = (x, y)
        case node, _, D, _, a:
            # "N is x,y from A"
            # N+(x,y) = A => N-A = (x,y)
            x, y = map(int, D.split(","))
            n, a = idx(node), idx(a)
            M[(i, n)] += 1
            M[(i, a)] -= 1
            R[(i, 0)], R[(i, 1)] = (x, y)
        case node, _, _, a, _, b:
            # "N is between A and B"
            # N = (A+B)/2 => N - (A+B)/2 = 0 => N-0.5A-0.5B = 0
            n, a, b = idx(node), idx(a), idx(b)
            M[(i, n)] += 1
            M[(i, a)] -= 0.5
            M[(i, b)] -= 0.5
            R[(i, 0)], R[(i, 1)] = (0, 0)


def dict_to_np(d: dict):
    matrix = np.zeros(
        (
            max(i for i, j in d) + 1,
            max(j for i, j in d) + 1,
        )
    )
    for idx, value in d.items():
        matrix[idx] = value
    return matrix


V, *_ = np.linalg.lstsq(dict_to_np(M), dict_to_np(R), rcond=None)
print(V[idx("SHOVEL")])
print(V[idx("X")])
