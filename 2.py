from AOC import get
from itertools import pairwise
P = get(2)
D = dict((a,i) for i,a in enumerate('roygbv'))

def length(path): return sum((D[b]-D[a])%6 or 6 for a,b in pairwise('r'+path))

def part1(): return length(P)

def part2():
    long = dict((a,i) for i,a in enumerate('rvbgyo'))
    return length(''.join(sorted(list(P), key=lambda x:long[x])))

if __name__ == '__main__':
    assert part1()==3225
    assert part2()==5455
