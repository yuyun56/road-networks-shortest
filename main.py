#!/usr/bin/env python3
"""32 Road Networks: Fastest Python Shortest Paths.

Reads T weighted directed networks. In the harness the batch is the
single file /input/<id>.in and answers go to /output/<id>.out; with no
/input file present it reads stdin and writes stdout (public sample).

Per network: 'N M S', a line of S hub indices, then M lines 'u v w'
(non-negative w). For each network print the count of nodes reachable
from the nearest hub and the sum of their shortest distances.

Method: one multi-source Dijkstra per network (all hubs seeded at 0).
Edges and heap entries are packed into single ints (node < 8192 needs
13 bits, weight <= 10^6 fits 20 bits), so the hot loop builds no
tuples: edge = v<<20 | w, heap entry = dist<<13 | node. Large inputs
parse and build CSR adjacency with numpy when available (its import
cost only pays off there); small inputs take the pure-Python path.
"""
import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def dijkstra(n, hubs, adj):
    dist = [INF] * n
    heap = []
    push = heappush
    pop = heappop
    for h in hubs:
        if dist[h]:
            dist[h] = 0
            push(heap, h)
    count = 0
    total = 0
    while heap:
        code = pop(heap)
        u = code & 8191
        d = code >> 13
        if d != dist[u]:
            continue
        count += 1
        total += d
        for e in adj[u]:
            v = e >> 20
            nd = d + (e & 1048575)
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << 13) | v)
    return f"{count} {total}"


def solve_pure(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        for _ in range(m):
            adj[nums[pos]].append((nums[pos + 1] << 20) | nums[pos + 2])
            pos += 3
        out.append(dijkstra(n, hubs, adj))
    return "\n".join(out) + "\n"


def solve_numpy(data):
    import numpy as np

    a = np.fromstring(data, dtype=np.int64, sep=" ")
    if a.size == 0:
        return ""
    pos = 1
    out = []
    for _ in range(int(a[0])):
        n, m, s = int(a[pos]), int(a[pos + 1]), int(a[pos + 2])
        pos += 3
        hubs = a[pos:pos + s].tolist()
        pos += s
        e = a[pos:pos + 3 * m].reshape(m, 3)
        pos += 3 * m
        es = e[np.argsort(e[:, 0], kind="stable")]
        packed = ((es[:, 1] << 20) | es[:, 2]).tolist()
        starts = [0] + np.cumsum(np.bincount(es[:, 0], minlength=n)).tolist()
        adj = [packed[starts[i]:starts[i + 1]] for i in range(n)]
        out.append(dijkstra(n, hubs, adj))
    return "\n".join(out) + "\n"


def solve(data):
    if len(data) > 1_000_000:
        try:
            return solve_numpy(data)
        except Exception:
            pass  # numpy unavailable: pure path is always correct
    return solve_pure(data)


def main():
    name = None
    try:
        for entry in os.listdir("/input"):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is not None:
        with open(os.path.join("/input", name), "rb") as fh:
            result = solve(fh.read())
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
            fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
