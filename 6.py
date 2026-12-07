from AOC import getlines
import networkx as nx
G = nx.Graph()
L = getlines(6)
for line in L:
    a,b = line.split('-')
    for c in b.split(','): G.add_edge(a,c)

def visualize():
    import matplotlib.pyplot as plt
    pos = nx.kamada_kawai_layout(G)
    T = "2026"
    A = nx.shortest_path_length(G, "1", T)
    B = nx.shortest_path_length(G, "2", T)
    C = nx.shortest_path_length(G, "3", T)
    def color(n):
        if n == "2026": return 'red'
        if n == "1" or nx.shortest_path_length(G, "1", n) == A: return 'orange'
        if n == "2" or nx.shortest_path_length(G, "2", n) == B: return 'yellow'
        if n == "3" or nx.shortest_path_length(G, "3", n) == C: return 'lightblue'
        return 'lightgreen'
    nx.draw(G, pos=pos, with_labels=True, node_color=[color(n) for n in G.nodes()], font_size=6, node_size=100)
    plt.show()

def orient():
    P = [(47,30,"1"), (29,59,"2"), (56,35,"3")]
    corners = [n for n, d in G.degree() if d == 2]
    s = min(nx.shortest_path_length(G, c, c2) for c in corners for c2 in corners if c != c2)+1
    for c in corners:
        for c2 in corners:
            if c==c2: continue
            L = []
            for px,py,n in P:
                A1 = nx.shortest_path_length(G, n, c)
                A2 = nx.shortest_path_length(G, n, c2)
                x = (A1 - A2 + s)//2
                y = A1 - x
                L.append((px-x,py-y))
            if len(set(L)) == 1: return L[0], c, c2, s

def part1():
    return nx.center(G)[0]

def part2():
    p0,c,c2,s = orient()
    A1 = nx.shortest_path_length(G, "2026", c)
    A2 = nx.shortest_path_length(G, "2026", c2)
    x = (A1 - A2 + s)//2
    y = A1 - x
    return p0[0]+x,p0[1]+y

if __name__ == '__main__':
    assert part1()=='770'
    assert part2()==(45,53)
