import time
from collections import Counter
from functools import reduce

from aocd.models import Puzzle

puzzle = Puzzle(2026, 1)

data = puzzle.input_data
start_time = time.time()

counts = Counter(map(int, data.split()))
ans1 = reduce(lambda x, y: x * y, (x[0] for x in counts.most_common(3)))

ans2 = reduce(
    lambda x, y: x * y, (x[0] for x in sorted(counts.items(), key=lambda x: x[1])[:3])
)
timer = time.time() - start_time
print(f"{ans1=}, {ans2=}, {timer=:.2f}s")
