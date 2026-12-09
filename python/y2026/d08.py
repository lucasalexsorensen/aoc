from math import isqrt

from utils import day_input

A, B, C = day_input(year=2026, day=8).splitlines()

seed = A.split()[1]
start = int(B.rsplit(maxsplit=1)[-1]) - 1
length = int(C.rsplit(maxsplit=1)[-1])
S = len(seed)


def sector(i: int) -> tuple[int, int]:
    # The index of a pw char is given by this formula (right hand side uses Gauss formula for triangle numbers)
    # with S being len of seed, and x being the sector (aka. step imdex)
    # We want to solve for x:
    # i = S + x*(x-1)/2
    # => i-S = x*(x-1)/2
    # => 2*(i-S) = x*(x-1)
    # => 2i-2S = x^2-x
    # => 0 = x^2-x-2i+2S
    # Recognized as a quadratic equation with a=1, b=-1, c=-2i+2S
    # D = b^2-4ac = 1 - 4*(-2i+2S) = 8i-8S+1
    # x = (1 + sqrt(D))/2

    D = 8 * (i - 1) - 8 * S + 1  # (i-1) to adjust for off-by-one err
    sec = (1 + isqrt(D)) // 2
    sec_start_idx = S + (sec) * (sec - 1) // 2
    offset = i - sec_start_idx - 1
    return sec, offset


def resolve_idx(i: int) -> int:
    if i <= S:
        return i
    sec, offset = sector(i)
    next_i = 2 * sec - 1 - offset
    return resolve_idx(next_i)


for o in [0, 100000000000000]:
    print(
        "".join(
            seed[resolve_idx(i) - 1]
            for i in range(o + start + 1, o + start + length + 1)
        )
    )
