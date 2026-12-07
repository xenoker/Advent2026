from AOC import grid, getlines
D = grid(3, filt='#')
S = len(getlines(3)[0])

def part1():
    boxes = 0
    for x,y in D.keys():
        for z in range(1,S+1):
            a,b = x+z, y+z
            if min(a,b)<0 or max(a,b)>S: break
            if not all(p in D for p in ((a,b),(a,y),(x,b))): continue
            boxes+=1
    return boxes

def part2():
    boxes = 0
    for x,y in D.keys():
        for a,b in D.keys():
            if a<=x or b<y: continue
            i,j = a-x, b-y
            if not all(p in D for p in ((a-j,b+i),(x-j,y+i))): continue
            boxes += 1
    return boxes

if __name__ == '__main__':
    assert part1()==303
    assert part2()==1147
