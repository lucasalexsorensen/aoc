from collections import defaultdict

import numpy as np

from utils import day_input

lines = day_input(year=2026, day=7).splitlines()


C = len(lines)
nodes = defaultdict(lambda: len(nodes))
# M is technically CxN, but I want to avoid a second pass. Instead, we allocate more than what is neededd and slice it
M = np.zeros((C, C * 2))
R = np.zeros((C, 2))

for i, line in enumerate(lines):
    match line.split():
        case node, _, _, D:
            # "N is at (x,y)"
            # N = (x,y)
            x, y = map(int, D.split(","))
            n = nodes[node]
            M[i, n] += 1
            R[i] = (x, y)
        case node, _, D, _, a:
            # "N is x,y from A"
            # N+(x,y) = A => N-A = (x,y)
            x, y = map(int, D.split(","))
            n, a = nodes[node], nodes[a]
            M[i, n] += 1
            M[i, a] -= 1
            R[i] = (x, y)
        case node, _, _, a, _, b:
            # "N is between A and B"
            # N = (A+B)/2 => N - (A+B)/2 = 0 => N-0.5A-0.5B = 0
            n, a, b = nodes[node], nodes[a], nodes[b]
            M[i, n] += 1
            M[i, a] -= 0.5
            M[i, b] -= 0.5
            R[i] = (0, 0)


N = len(nodes)
V, *_ = np.linalg.lstsq(M[:, :N], R, rcond=None)
print("p1", V[nodes["SHOVEL"]])
print("p2", V[nodes["X"]])
