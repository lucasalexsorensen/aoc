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
# Start by ruling out all illegal sequence lengths
# Then, from the full list of legal sequence lengths, we need to pick the smallest sequence length whose multiples also are valid
gigacode = "".join(barcodes)
L = len(gigacode)

illegal = set()
chars = [(i, char) for i, char in enumerate(gigacode) if char != "?"]
for (i, a), (j, b) in combinations(chars, 2):
    if a != b:
        illegal.add(j - i)


legal = set(range(L)) - illegal - {0}
D = max(legal)
for d in sorted(legal):
    if all((d * i) in legal for i in range(1, ceil(D / d))):
        print("p2", d)
        break
