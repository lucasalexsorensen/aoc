from itertools import combinations

from utils import file_path

# PART ONE STRATEGY
# First, we scan all the lines for segments
# e.g. "#......#..#" => 3 segments,  "#_________#", "#______#..." and ".......#__#".
# These are encoded as start/stop tuples, e.g. (0,10), (0,7) and (7,10)
# Each segment has a length L, calculated as stop-start
# Now, in a second pass:
#   Loop through each scanned line segment and compute L.
#   Look at the scanned line segments L rows down. If the scanned segments at this row contains the same segment, we have a match
lines = file_path(year=2026, day=3).read_text().splitlines()
segments = {
    r: set(combinations((c for c, char in enumerate(line) if char == "#"), 2))
    for r, line in enumerate(lines)
}
p1 = 0
for i, line_segs in segments.items():
    for line_seg in line_segs:
        L = line_seg[1] - line_seg[0]
        p1 += int(line_seg in segments.get(i + L, set()))
print("p1", p1)

# PART TWO STRATEGY
# Every pair of points (A,B) constitutes a vector, AB.
# The remaining 2 corners can be found by rotating AB clockwise, and adding it to A and B
# If all 4 corners have a "#" marked in the grid, we count it as a square
points = {
    complex(r, c)
    for r, line in enumerate(lines)
    for c, char in enumerate(line)
    if char == "#"
}
p2 = 0
seen = set()
for a, b in combinations(sorted(points, key=lambda p: (p.imag, p.real)), 2):
    if a.real < b.real:
        vec = b - a
        vec_cw = vec * -1j
        if a + vec_cw in points and b + vec_cw in points:
            p2 += 1

print("p2", p2)
