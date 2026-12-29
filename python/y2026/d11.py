from utils import day_input


def eval(acc=2026) -> int:
    for line in day_input(year=2026, day=11).splitlines():
        words = line.split()
        if "<" in line:
            condition = acc < int(words[-1])
        elif ">" in line:
            condition = acc > int(words[-1])
        else:
            condition = True
        if not condition:
            continue
        if words[3] == "+":
            acc += int(words[4])
        elif words[3] == "-":
            acc = int(words[2]) - acc
    return acc


print("p1", eval(2026))

A = [
    412,
    415,
    416,
    421,
    422,
    423,
    424,
    429,
    430,
    433,
    438,
    441,
    442,
    447,
    448,
    449,
    450,
    455,
    456,
    459,
    460,
    463,
    464,
    469,
    470,
    471,
    472,
    477,
    478,
    481,
    486,
    489,
    490,
    495,
    496,
    497,
    498,
    503,
    504,
    507,
]

print([b - a for a, b in zip(A[:-1], A[1:])])
