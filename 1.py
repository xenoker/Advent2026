from AOC import getlines
from collections import Counter
from math import prod
L = getlines(1, int)

def part1():
    return prod(x[0] for x in Counter(L).most_common(3))

def part2():
     return prod(x[0] for x in Counter(L).most_common()[-3:])

if __name__ == '__main__':
    assert part1()==206750750
    assert part2()==25145320
