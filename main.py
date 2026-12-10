"""Single-source shortest paths on a sparse directed graph.

Reads one case from the sole file in /input and writes answers to the
matching file in /output.  Queries are grouped by source so each distinct
source costs one Dijkstra run, stopped as soon as every target asked from
that source is settled.  Distances live in flat lists guarded by a
generation stamp, so hundreds of sources over a large node set never pay
for a fresh O(N) distance array each.
"""

import os
import sys
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]

    # Adjacency as a list of (to, weight) lists.  Self-loops can never
    # shorten a path with non-negative weights, so they are dropped here.
    adj = [[] for _ in range(n)]
    i = 3
    end = 3 + 3 * m
    while i < end:
        u = nums[i]
        v = nums[i + 1]
        if u != v:
            adj[u].append((v, nums[i + 2]))
        i += 3

    # Group query positions by source; answers stay in input order.
    answers = [-1] * q
    by_source = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            answers[qi] = 0
        else:
            bucket = by_source.get(s)
            if bucket is None:
                by_source[s] = [(t, qi)]
            else:
                bucket.append((t, qi))

    if not by_source:
        return ("\n".join(map(str, answers)) + "\n").encode()

    dist = [0] * n
    stamp = [0] * n
    # Targets get the same generation-stamp treatment as distances: a flat
    # list probe per settled node beats hashing into a set on every pop.
    target_stamp = [0] * n
    generation = 0

    for s, wanted in by_source.items():
        if not adj[s]:
            continue  # nothing leaves s; every answer stays -1
        generation += 1
        remaining = 0
        for t, _ in wanted:
            if target_stamp[t] != generation:
                target_stamp[t] = generation
                remaining += 1

        dist[s] = 0
        stamp[s] = generation
        heap = [(0, s)]
        pop = heappop
        push = heappush

        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue  # stale entry superseded by a shorter path
            if target_stamp[u] == generation:
                target_stamp[u] = 0  # count each distinct target once
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if stamp[v] != generation:
                    stamp[v] = generation
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

        for t, qi in wanted:
            if stamp[t] == generation:
                answers[qi] = dist[t]

    return ("\n".join(map(str, answers)) + "\n").encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out_name, "wb") as fh:
            fh.write(solve(data))
    else:
        # Local fallback only; grading always provides /input.
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
