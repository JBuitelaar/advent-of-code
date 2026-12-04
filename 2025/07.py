import time

from aocd.models import Puzzle

puzzle = Puzzle(2025, 7)

#  data = puzzle.examples[0].input_data
data = puzzle.input_data

start_time = time.time()


first_line, *lines = data.strip().split("\n")
locs = {first_line.index("S"): 1}

ans1 = 0

for line in lines:
    new_locs = {}
    for loc, c in locs.items():
        if line[loc] == "^":
            ans1 += 1
            locs_next = [loc - 1, loc + 1]
        else:
            locs_next = [loc]

        for loc_next in locs_next:
            new_locs[loc_next] = new_locs.get(loc_next, 0) + c
    locs = new_locs

ans2 = sum(locs.values())
timer = time.time() - start_time
print(f"{ans1=}, {ans2=} {timer=:.2f}s")
