from collections import defaultdict
from itertools import combinations, cycle, product
from math import ceil

from utils import file_path

barcodes = file_path(year=2026, day=4).read_text().splitlines()


# PART 1:
# Naïve approach. Runtime is O(L^2 * 6^W), where L is barcode length and W is # of wildcards in the barcode
def solve(barcode: str) -> int:
    for i in range(len(barcode)):
        seq = list(barcode[: (i + 1)])
        wildcard_indices = [i for i, c in enumerate(seq) if c == "?"]
        for p in product(*["roygbv"] * len(wildcard_indices)):
            for j, assignment in enumerate(p):
                seq[wildcard_indices[j]] = assignment
            if all(c1 == c2 or c1 == "?" for c1, c2 in zip(barcode, cycle(seq))):
                return i + 1
    return 0


print("p1", sum(solve(b) for b in barcodes))


# PART 2:
# Start by ruling out all illegal sequence lengths. This can be done pretty efficiently by shifting and comparing bitsets
# Then, from the full list of legal sequence lengths, we need to pick the smallest sequence length whose multiples also are valid
gigacode = "".join(barcodes)
L = len(gigacode)

masks = defaultdict(int)
for i, c in enumerate(gigacode):
    if c == "?":
        continue
    masks[c] |= 1 << i
known = sum(masks.values())


def is_legal(d: int):
    return not any((m >> d) & (known ^ m) for m in masks.values())


legal = {d for d in range(1, L + 1) if is_legal(d)}
D = max(legal)
for d in sorted(legal):
    if all(k in legal for k in range(d, L, d)):
        print("p2", d)
        break
