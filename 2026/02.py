import time
from collections import Counter

from aocd.models import Puzzle

puzzle = Puzzle(2026, 2)

# data = puzzle.examples[0].input_data
# print(f"Example: \n{data}\n{"="*80}")

data = puzzle.input_data

### PART 1 ###

start_time = time.time()

waypoints = {c: i for i, c in enumerate("roygbv")}

rounds = 0
prev = 0
for v in data:
    loc = waypoints[v]
    if loc <= prev:
        rounds += 1
    prev = loc

ans1 = rounds * len(waypoints) + loc

timer = time.time() - start_time
print(f"{ans1=}, {timer=:.2f}s")

### PART 2 ###

count = Counter(data)
ans2 = (sum(count.values()) - 1) * len(waypoints) + 1

timer = time.time() - start_time
print(f"{ans2=}, {timer=:.2f}s")
