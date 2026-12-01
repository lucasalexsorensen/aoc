from collections import Counter
from math import prod

from utils import file_path

nums = Counter(file_path(year=2026, day=1).read_text().splitlines())


def result(p1: bool):
    return prod(
        int(c[0]) for c in sorted(nums.items(), key=lambda x: x[1], reverse=p1)[:3]
    )


print("p1", result(p1=True))
print("p2", result(p1=False))
