from collections import deque
from functools import partial
from itertools import product

from utils import file_path


# PART 1 STRATEGY:
# We are given 9 distinct buttons in our input. We simply need to check all 3-length sequences sampled from these 9 buttons (9^3=729 arrangements)
# Thus, exponential complexity
def fn(acc: int, btn: str) -> int:
    match (btn[1], btn[2]):
        case ("*", _):
            return acc * int(btn[-2])
        case ("/", _):
            return acc // int(btn[-2])
        case ("o", _):
            return int(f"{acc:o}")
        case ("b", _):
            return int(f"{acc}"[:-1] or "0")
        case (_, "-"):
            return int(f"{acc}".replace(btn[1], btn[-2]))
        case _:
            return int(f"{acc}{btn[1]}")


buttons = [partial(fn, btn=b) for b in file_path(year=2026, day=5).read_text().split()]
print("p1", sum(set(b3(b2(b1(0))) for b1, b2, b3 in product(buttons, repeat=3))))

# PART 2 STRATEGY:
Q = deque([0])
seen = set()
while Q:
    q = Q.popleft()
    if q in seen or q >= 10_000:
        continue
    seen.add(q)
    for btn in buttons:
        Q.append(btn(q))

print("p2", sum(seen))
