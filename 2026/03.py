import itertools
import time

from aocd.models import Puzzle

puzzle = Puzzle(2026, 3)


data = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

# print(f"Example: \n{data}\n{"="*80}")

data = puzzle.input_data

start_time = time.time()

trees = {
    (x, y)
    for y, line in enumerate(data.strip().split("\n"))
    for x, char in enumerate(line)
    if char == "#"
}
sorted_trees = sorted(trees)


def is_square_1(x1, y1, x2, y2):
    if x1 != x2:
        return False
    dist = y2 - y1
    return (x1 + dist, y1) in trees and (x2 + dist, y2) in trees
    # print((x1, y1), (x2, y2), (x1+dist, y1), (x2+dist, y2))


ans1 = sum(is_square_1(*p1, *p2) for p1, p2 in itertools.combinations(sorted_trees, 2))

timer = time.time() - start_time
print(f"{ans1=}, {timer=:.2f}s")


def is_square_2(x1, y1, x2, y2):
    distx = x2 - x1
    disty = y2 - y1
    (x3, y3) = (x2 - disty, y2 + distx)
    (x4, y4) = (x3 - distx, y3 - disty)
    return (x3, y3) in trees and (x4, y4) in trees


ans2 = (
    sum(is_square_2(*p1, *p2) for p1, p2 in itertools.combinations(sorted_trees, 2))
    // 2
)

timer = time.time() - start_time
print(f"{ans2=}, {timer=:.2f}s")
