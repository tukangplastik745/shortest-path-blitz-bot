"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
INPUT_DIR / OUTPUT_DIR env vars override the directories (local testing).

Algorithm: one Dijkstra (binary heap) per distinct query source, with
early stop once every distinct target of that source is settled.
Adjacency as per-node lists of (v, w) tuples; generation-stamp distance
array (no O(N) re-initialisation per source); repeated (s, t) pairs
answered once. Dial buckets replace the heap when the maximum edge
weight is at most 64. Exact Python integers throughout (answers can
exceed 2**53).
"""

import os
from collections import deque
from heapq import heappop, heappush

INF_STAMP = 0  # dist[] is only valid where seen[] == current generation


def solve_case(nums):
    n = nums[0]
    m = nums[1]
    q = nums[2]
    # edges occupy nums[3 : 3 + 3*m], queries follow
    ebase = 3
    qbase = 3 + 3 * m

    ans = [-1] * q

    if m == 0:
        # No edges: only s == t is reachable (distance 0).
        for i in range(q):
            if nums[qbase + 2 * i] == nums[qbase + 2 * i + 1]:
                ans[i] = 0
        return ans

    # ---- adjacency as lists of (v, w) tuples ----
    adj = [[] for _ in range(n)]
    mw = 0
    for i in range(ebase, ebase + 3 * m, 3):
        w = nums[i + 2]
        if w > mw:
            mw = w
        adj[nums[i]].append((nums[i + 1], w))

    # ---- group queries by source, dedupe targets ----
    by_src = {}
    for i in range(q):
        src = nums[qbase + 2 * i]
        tgt = nums[qbase + 2 * i + 1]
        d = by_src.get(src)
        if d is None:
            by_src[src] = {tgt: [i]}
        else:
            lst = d.get(tgt)
            if lst is None:
                d[tgt] = [i]
            else:
                lst.append(i)

    dist = [0] * n
    seen = [0] * n
    gen = 0
    hpop = heappop
    hpush = heappush

    for src, tmap in by_src.items():
        # s == t answers 0 without searching
        self_q = tmap.pop(src, None)
        if self_q is not None:
            for i in self_q:
                ans[i] = 0
        if not tmap:
            continue
        if not adj[src]:
            # source has no outgoing edges: everything else unreachable
            continue
        gen += 1
        dist[src] = 0
        seen[src] = gen
        rem = len(tmap)
        tget = tmap.get
        if mw <= 64:
            # Dial buckets: weights in [0, mw]; any queued distance lies in
            # [cur_d, cur_d + mw], so mw+1 circular buckets suffice.
            # `nonempty` counts non-empty buckets (O(1) emptiness test).
            nb = mw + 1
            buckets = [deque() for _ in range(nb)]
            buckets[0].append(src)
            nonempty = 1
            cur_d = 0
            while rem and nonempty:
                b = buckets[cur_d % nb]
                if not b:
                    cur_d += 1
                    continue
                u = b.popleft()
                if not b:
                    nonempty -= 1
                if seen[u] != gen or dist[u] != cur_d:
                    continue
                hit = tget(u)
                if hit is not None:
                    for i in hit:
                        ans[i] = cur_d
                    rem -= 1
                    if rem == 0:
                        break
                for v, w in adj[u]:
                    nd = cur_d + w
                    if seen[v] != gen or nd < dist[v]:
                        dist[v] = nd
                        seen[v] = gen
                        nbkt = buckets[nd % nb]
                        if not nbkt:
                            nonempty += 1
                        nbkt.append(v)
            continue
        heap = [(0, src)]
        while heap and rem:
            d, u = hpop(heap)
            if seen[u] != gen or dist[u] != d:
                continue
            hit = tget(u)
            if hit is not None:
                for i in hit:
                    ans[i] = d
                rem -= 1
                if rem == 0:
                    break
            # relax outgoing edges
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != gen or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = gen
                    hpush(heap, (nd, v))
    return ans


def main():
    in_dir = os.environ.get("INPUT_DIR", "/input")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    in_name = None
    for nm in os.listdir(in_dir):
        if nm.endswith(".in"):
            in_name = nm
            break
    if in_name is None:
        names = os.listdir(in_dir)
        in_name = names[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    ans = solve_case(nums)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
        f.write("\n".join(map(str, ans)).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
