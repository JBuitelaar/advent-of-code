import time
from aocd.models import Puzzle
import re
import sys
import itertools
import math
from collections import defaultdict, Counter, deque
from functools import reduce, cache
from dataclasses import dataclass
from dotenv import load_dotenv
from heapq import heappop, heappush
from bisect import bisect
# sys.setrecursionlimit(10**6)

puzzle = Puzzle(2026, 1)


# Throw this away before committing:
from aocd import submit


data = puzzle.examples[0].input_data
print(f"Example: \n{data}\n{"="*80}")

# data = puzzle.input_data
# print(data[:300],"...")

start_time = time.time()

### PART 1 ###
ans1 = 0

lines = data.strip().split("\n")
# p1,p2 = data.strip().split("\n\n")
# [line for line in lines]
# ns = [list(map(int, re.findall(r"-?\d+", line))) for line in lines]
for line in lines:
    vals = line.split()





timer = time.time() - start_time
print(f"{ans1=}, {timer=:.2f}s")
# submit(ans1)

### PART 2 ###
ans2 = 0




timer = time.time() - start_time
print(f"{ans2=}, {timer=:.2f}s")
# submit(ans2)
