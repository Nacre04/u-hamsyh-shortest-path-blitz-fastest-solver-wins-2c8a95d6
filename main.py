"""Shortest Path Blitz — exact single-source shortest path solver.

Reads the single case file in /input/<id>.in and writes one answer per
query to /output/<id>.out: the exact minimum total weight of a directed
path from s to t, or -1 when t is unreachable.

Python 3.13, standard library only, no network.

Speed: one Dijkstra (binary heap) per distinct query source, with an
early stop once every target of that source is settled; flat adjacency
arrays (head / to / weight / next) so edge relaxation is tight index
arithmetic; distances reset only over the nodes a search touched, so a
test with hundreds of sources never pays a fresh O(N) list per source.
"""

import os

from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    p = 0
    n = nums[p]
    m = nums[p + 1]
    q = nums[p + 2]
    p += 3

    # Flat adjacency: head[u] is the first edge index out of u, or -1.
    head = [-1] * n
    to = [0] * m
    wt = [0] * m
    nxt = [-1] * m
    for e in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        to[e] = v
        wt[e] = w
        nxt[e] = head[u]
        head[u] = e

    # Group query indices by source; each distinct source is searched once.
    by_src = {}
    for qi in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, qi)]
        else:
            lst.append((t, qi))

    answers = [-1] * q
    dist = [INF] * n
    touched = []  # nodes whose dist left INF in the current search
    push = heappush
    pop = heappop

    for s, qs in by_src.items():
        targets = {}
        for t, qi in qs:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)
        remaining = len(targets)

        for v in touched:
            dist[v] = INF
        del touched[:]

        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            lst = targets.get(u)
            if lst is not None:
                for qi in lst:
                    answers[qi] = d
                remaining -= 1
                if not remaining:
                    break
            e = head[u]
            while e != -1:
                v = to[e]
                nd = d + wt[e]
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
                e = nxt[e]

    return ("\n".join(str(a) for a in answers) + "\n").encode()


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    case_id = names[0]
    with open(os.path.join(in_dir, case_id), "rb") as fh:
        data = fh.read()
    out = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = case_id[:-3] + ".out" if case_id.endswith(".in") else case_id + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
