"""Fastest minimum spanning tree solver for make.fun's MST Blitz.

Kruskal with every edge packed into one Python integer: the weight in the
high bits, the two endpoints in 16 bits apiece.  Sorting a list of ints is
much faster than sorting tuples, and each key unpacks back in O(1).  The
disjoint-set forest keeps a negative size at every root (union by size) and
halves the path on the way up, so finds stay near O(1) amortised.
"""
import os

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    name = next(x for x in os.listdir(IN_DIR) if x.endswith(".in"))
    with open(IN_DIR + "/" + name, "rb") as f:
        a = list(map(int, f.read().split()))
    n = a[0]
    keys = [(w << 32) | (u << 16) | v for u, v, w in zip(a[2::3], a[3::3], a[4::3])]
    keys.sort()

    parent = [-1] * n
    total = 0
    joined = 0
    need = n - 1
    for key in keys:
        u = (key >> 16) & 65535
        v = key & 65535
        while parent[u] >= 0:
            pu = parent[u]
            if parent[pu] >= 0:
                parent[u] = parent[pu]
            u = parent[u]
        while parent[v] >= 0:
            pv = parent[v]
            if parent[pv] >= 0:
                parent[v] = parent[pv]
            v = parent[v]
        if u != v:
            if parent[u] > parent[v]:
                u, v = v, u
            parent[u] += parent[v]
            parent[v] = u
            total += key >> 32
            joined += 1
            if joined == need:
                break

    with open(OUT_DIR + "/" + name[:-3] + ".out", "w") as f:
        f.write(str(total if joined == need else -1))
        f.write("\n")


main()
