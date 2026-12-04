import itertools
import math
import time

from aocd.models import Puzzle

puzzle = Puzzle(2025, 8)

#  data = puzzle.examples[0].input_data
# connect_count=10
# print(f"Example: \n{data}\n{"="*80}")

data = puzzle.input_data
connect_count = 1000

start_time = time.time()

lines = data.strip().split("\n")
points = [tuple(map(int, line.split(","))) for line in lines]
combs = itertools.combinations(points, 2)
distances = sorted([(math.dist(p1, p2), (p1, p2)) for p1, p2 in combs])

all_groups = set()
for ix, (_, conn) in enumerate(distances):
    new_group = frozenset(conn)
    for p in conn:
        for group in all_groups:
            if p in group:
                all_groups.remove(group)
                new_group |= group
                break

    if len(all_groups) == 0 and len(new_group) == len(points):
        ans2 = conn[0][0] * conn[1][0]
        break

    all_groups.add(new_group)

    if ix + 1 == connect_count:
        sorted_sizes = sorted([len(g) for g in all_groups])
        ans1 = math.prod(sorted_sizes[-3:])
        timer = time.time() - start_time
        print(f"{ans1=}, {timer=:.2f}s")


timer = time.time() - start_time
print(f"{ans2=}, {timer=:.2f}s")
