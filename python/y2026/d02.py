from collections import Counter
from itertools import pairwise, permutations

from utils import day_input

sequence = "roygbv"


def d(a: str, b: str) -> int:
    diff = sequence.index(b) - sequence.index(a)
    if diff <= 0:
        diff += len(sequence)
    return diff


dist = {a: {b: d(a, b) for b in sequence} for a in sequence}


program = day_input(year=2026, day=2)


def cost(p: str):
    return sum(dist[a][b] for a, b in pairwise("r" + p))


print("p1", cost(program))


ctr = Counter(program)

print(
    "p2",
    max(
        cost("".join(sorted(program, key=lambda k: o.index(k))))
        for o in permutations(
            ctr,
        )
    ),
)
