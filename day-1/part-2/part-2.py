from collections import Counter
from operator import mul
from functools import reduce
lines = []
with open('input.txt') as f:
    lines = list(map(int, f.readlines()))

counted = Counter(lines)
print(reduce(mul, (x[0] for x in counted.most_common()[-3:])))