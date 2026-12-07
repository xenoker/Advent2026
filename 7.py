from AOC import getlines
from z3 import  Real, Solver, sat
C = [(x[0], tuple(x[1:])) for x in [line.replace(',',' ').split() for line in getlines(7)]]
D = dict(C)

def get(name):
    L = D.get(name,[])
    if L[1]=='at': return int(L[2]),int(L[3])
    if L[3]=='from':
        a,b = get(L[4])
        return a+int(L[1]), b+int(L[2])
    if L[1] == 'between':
        a,b = get(L[2])
        c,d = get(L[4])
        return (a+c)//2, (b+d)//2

def part1():
    return get('SHOVEL')

def part2():
    solver = Solver()
    locs = {}
    def loc(name):
        if name not in locs: locs[name] = (Real(name+'_x'), Real(name+'_y'))
        return locs[name]
    for name, c in C:
        x, y = loc(name)
        if c[1] == 'at':
            solver.add(x == int(c[2]), y == int(c[3]))
        elif c[3] == 'from':
            x2, y2 = loc(c[4])
            solver.add(x == x2+int(c[1]), y == y2+int(c[2]))
        else:
            x1,y1 = loc(c[2])
            x2,y2 = loc(c[4])
            solver.add(x==(x1+x2)/2, y==(y1+y2)/2)
    assert solver.check() == sat
    model = solver.model()
    return tuple(model.eval(z) for z in loc('X') )

if __name__ == '__main__':
    assert part1()==(15589, 12211)
    assert part2()==(15026, 12341)
