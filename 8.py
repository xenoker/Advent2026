from AOC import getlines, grid, D4, D8
from z3 import Int, Solver, sat
L = [x.split()[-1] for x in getlines(8)]
seed, start, plen = L[0], int(L[1]), int(L[2])

def part1():
    s = str(seed)+seed[0]
    for i in range(100):
        s = s+s[i+2+i:i:-1]
        if len(s)>start+plen: break
    return s[start-1:start+plen-1]

def part2():
    start2 = start+100000000000000
    def length(n): return len(seed)+ n*(n+3)/2
    def charn(index):
        while index >= len(seed):
            n = Int('rounds')
            solver = Solver()
            solver.add(n>=1, length(n-1)<=index, length(n)>index)
            assert solver.check() == sat
            model = solver.model()
            roundn = model.eval(n).as_long()
            plength = model.eval(length(n-1)).as_long()
            index = 2*roundn - (index-plength)
        return seed[index]
    return ''.join(map(charn, range(start2-1, start2-1+plen)))

if __name__ == '__main__':
    assert part1()=='ktwbdknvwtcdktwb'
    assert part2()=='dctvwbwtkdctvkdb'
