"""Finite checks for the rooted graph families. Run with python3 check.py."""
from collections import Counter
from itertools import combinations, product

def representative(n, g, d):
    edges = [(i, (i+1) % g) for i in range(g)]
    if g < n:
        edges.append((0, g))
        edges.extend((i, i+1) for i in range(g, n-1))
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return adj, (g+d-1 if d else 1)

def check_polynomial(graph):
    adj, mark = graph
    n = len(adj)
    counts = Counter()
    for size in range(n+1):
        for subset in combinations(range(n), size):
            if all(i in adj[j] for i, j in combinations(subset, 2)):
                counts[size, int(mark in subset)] += 1
    assert counts == {(0,0):1, (1,0):n-1, (1,1):1, (2,0):n-2, (2,1):2}

def rooted_map(source, target):
    a, v = source
    b, w = target
    f = {v:w}
    def extend():
        if len(f) == len(a):
            return True
        x = max(set(range(len(a))) - f.keys(), key=lambda u: len(a[u] & f.keys()))
        candidates = set(range(len(b)))
        for u in a[x] & f.keys():
            candidates.intersection_update(b[f[u]])
        for z in candidates:
            f[x] = z
            if extend():
                return True
            del f[x]
        return False
    return extend()

if not __debug__:
    raise RuntimeError("Enable assertions")
graphs = {}
for n in range(6,13,2):
    pairs = [(n,0)] + [(g,d) for g in range(5,n,2) for d in range(n-g)]
    assert len(pairs) == 1+(n//2-2)**2
    for g,d in pairs:
        graphs[n,g,d] = representative(n,g,d)
        check_polynomial(graphs[n,g,d])
    print(n, "vertices,", len(pairs), "representatives")
for s,t in product(graphs, repeat=2):
    _,g,d = s
    _,h,e = t
    expected = g%2 == 0 or (h%2 == 1 and g>=h and g+2*d>=h+2*e)
    assert rooted_map(graphs[s],graphs[t]) == expected, (s,t)
print(len(graphs), "clique polynomials and", len(graphs)**2, "ordered map tests agree.")


def bouquet(k, mask):
    adj = [set()]
    arms = []
    for i in range(k):
        even = int(not (mask & (1 << i)))
        d, g = 2*k-1-2*i+even, 5+2*i-even
        arms.append((d, g))
        v = len(adj)
        adj.extend(set() for _ in range(d+g-1))
        walk = [0, *range(v, len(adj)), v+d-1]
        for a, b in zip(walk, walk[1:]):
            adj[a].add(b)
            adj[b].add(a)
    n = 1+k*(2*k+3)
    assert len(adj) == n and len(adj[0]) == k
    assert sum(map(len, adj)) == 2*(n-1+k)
    assert all(not adj[a] & adj[b] for a in range(n) for b in adj[a])
    return adj, arms

def reaches(adj, v, length):
    endpoints = {v}
    for _ in range(length):
        endpoints = {w for u in endpoints for w in adj[u]}
    return endpoints

for k in range(1,6):
    family = [bouquet(k, mask) for mask in range(2**k)]
    for t, (adj, _) in enumerate(family):
        possible = {}
        for s, (_, arms) in enumerate(family):
            for d,g in arms:
                if (d,g) not in possible:
                    possible[d,g] = any(u in reaches(adj,u,g) for u in reaches(adj,0,d))
            found = all(possible[p] for p in arms)
            assert found == ((s & t) == s)
    print(k, "arms,", len(family), "graphs,", len(family)**2, "ordered walk tests agree.")

