from AOC import getlines
L = getlines(4)

def bar(code): return next(i for i in range(1,len(code)+1) if all(len(set(code[j::i])-set('?'))<=1 for j in range(i)))

def part1(): return sum(bar(x) for x in L)

def part2(): return bar(''.join(L))

if __name__ == '__main__':
    assert part1()==8122
    assert part2()==1902
