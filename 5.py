from AOC import get
from heapq import heapify, heappop, heappush
from itertools import product
L = get(5).split()

class microwave:
    def __init__(self):
        self.val = 0
    def do_op(self, txt):
        if txt[1] == '*': self.val *= int(txt[2:-1])
        elif txt[1] == '/': self.val //= int(txt[2:-1])
        elif txt[2] == '-': self.op_rep(txt[1],txt[4])
        elif txt == "[oct]": self.val = int(oct(self.val)[2:])
        elif txt == "[bksp]": self.val = self.val // 10
        else: self.val = self.val*10 + int(txt[1])
    def do_ops(self, ops):
        for op in ops: self.do_op(op)
        return self.val
    def op_rep(self, a, b):
        self.val = int(str(self.val).replace(a,b))

def part1():
    S = set()
    for i in range(1,4):
        for p in product(L,repeat=i):
            S.add(microwave().do_ops(p))
    return sum(S)
            
def part2():
    S,H = set(), [0]
    heapify(H)
    M = microwave()
    while H:
        val = heappop(H)
        for b in L:
            M.val = val
            M.do_op(b)
            new = M.val
            if new > 9999 or new in S: continue
            heappush(H,new)
            S.add(new)
    return sum(S)
    
if __name__ == '__main__':
    assert part1()==17661
    assert part2()==42533537
