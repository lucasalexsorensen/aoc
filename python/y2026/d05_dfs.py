import unittest
from collections import defaultdict
from functools import cache, partial
from itertools import product
from typing import Iterator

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
# We need to find all distinct reachable numbers in the range (0-9999). We can hit as many buttons as we like.
# For this approach, we'll work backwards to rule out which of the numbers in the range 0-9999 can be ruled out

# For example, take "9994" as a case, and the set of buttons [oct] [1->9] [9] [/3] [0->5] [*9] [bksp] [*7] [4]
# For this number, we can rule out:
# - [oct], since the number contains digits > 7
# - [9], since the number doesn't end with a 9
# - [/3], since 9999*3 is > the max number size (which is 9999)
# - [0->5], can be pruned since the number doesn't contain a 5
# - [*9], since 9994 is not divisible by 9
# - [bksp], since 9994 is already max length
# - [*7], since 9994 is not divisible by 7
# Thus, we need to check these branches:
# - [1->9] is valid coming from ["9914", "9194", "9114", "1994", "1914", "1194", "1114"]
# - [4] would be valid coming from ["999"]

# Now, consider "999"
# We can rule out everything except [1->9], [9], [/3], [*9], [bksp]
# ... recursively continue


@cache
def replacement_parents(btn: str) -> dict[int, list[int]]:
    a, b = btn[1:-1].split("->")
    parents = defaultdict(list)

    for p in range(10000):
        r = int(str(p).replace(a, b))

        if r <= 9999 and r != p:
            parents[r].append(p)

    return parents


# This function takes a given output and returns all of the input numbers that could have produced that same output (if there are any)
# We can build such a function for each type of btn
def inv_fn(output: int, btn: str) -> Iterator[int]:
    match (btn[1], btn[2]):
        case ("*", _):
            coef = int(btn[-2])
            if output % coef == 0:
                yield output // coef
        case ("/", _):
            coef = int(btn[-2])
            for r in range(output * coef, (output + 1) * coef):
                if r <= 9999:
                    yield r
        case ("o", _):
            try:
                if output <= 7777:
                    result = int(str(output), 8)
                    if result != output:
                        yield result
            except ValueError:
                pass
        case ("b", _):
            if output < 1000:
                for d in range(10):
                    yield int(f"{output}{d}")
        case (_, "-"):
            yield from replacement_parents(btn).get(output, ())
        case _:
            a = btn[1]
            if f"{output}".endswith(a):
                yield int(f"{output}"[:-1] or 0)


inv_buttons = [
    partial(inv_fn, btn=b) for b in file_path(year=2026, day=5).read_text().split()
]

known_possible = set()


def is_possible(n: int, seen: set):
    if n == 0 or n in known_possible:
        return True
    if n in seen:
        return False
    seen.add(n)
    for inv_btn in inv_buttons:
        for p in inv_btn(n):
            if is_possible(p, seen):
                known_possible.add(n)
                return True
    return False


print("p2", sum(n for n in range(10000) if is_possible(n, set())))


class TestInvFn(unittest.TestCase):
    def test_mul(self):
        self.assertCountEqual(inv_fn(999, "[*9]"), [111])
        self.assertCountEqual(inv_fn(200, "[*9]"), [])

    def test_div(self):
        self.assertCountEqual(
            inv_fn(111, "[/9]"), [999, 1000, 1001, 1002, 1003, 1004, 1005, 1006, 1007]
        )
        self.assertCountEqual(inv_fn(1111, "[/9]"), [9999])
        self.assertCountEqual(inv_fn(1200, "[/9]"), [])
        self.assertCountEqual(inv_fn(8192, "[/2]"), [])
        self.assertCountEqual(
            list(inv_fn(16, "[/7]")), [112, 113, 114, 115, 116, 117, 118]
        )

    def test_octal(self):
        self.assertCountEqual(inv_fn(7777, "[oct]"), [4095])
        self.assertCountEqual(inv_fn(777, "[oct]"), [511])
        self.assertCountEqual(inv_fn(999, "[oct]"), [])
        self.assertCountEqual(inv_fn(77770, "[oct]"), [])
        self.assertCountEqual(inv_fn(1, "[oct]"), [])

    def test_backspace(self):
        self.assertCountEqual(inv_fn(9999, "[bsp]"), [])
        self.assertCountEqual(
            inv_fn(999, "[bsp]"),
            [
                9990,
                9991,
                9992,
                9993,
                9994,
                9995,
                9996,
                9997,
                9998,
                9999,
            ],
        )

    def test_replace(self):
        self.assertEqual(
            list(inv_fn(9994, "[1->9]")), [9914, 9194, 9114, 1994, 1914, 1194, 1114]
        )
        self.assertEqual(list(inv_fn(9994, "[0->5]")), [])

    def test_append(self):
        self.assertEqual(list(inv_fn(9994, "[4]")), [999])
        self.assertEqual(list(inv_fn(7, "[7]")), [0])
        self.assertEqual(list(inv_fn(7, "[4]")), [])
