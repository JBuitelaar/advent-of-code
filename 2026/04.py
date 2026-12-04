import time
from itertools import islice

from aocd.models import Puzzle

puzzle = Puzzle(2026, 4)

# data = puzzle.examples[0].input_data
# print(f"Example: \n{data}\n{"="*80}")

data = puzzle.input_data
start_time = time.time()

### PART 1 ###

lines = data.strip().split("\n")


def solve(line):
    for count in range(1, len(line)):
        if all(
            len(set(islice(line, j, None, count)) - {"?"}) <= 1 for j in range(count)
        ):
            # print(f"{line}: {count=}")
            return count
    # print(f"{line}: no valid count found")
    return len(line)


ans1 = sum(solve(line) for line in lines)

timer = time.time() - start_time
print(f"{ans1=}, {timer=:.2f}s")

### PART 2 ###
ans2 = solve("".join(lines))

timer = time.time() - start_time
print(f"{ans2=}, {timer=:.2f}s")
