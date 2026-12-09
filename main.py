from os import listdir
from heapq import heappush, heappop


def main():
    name = listdir("/input")[0]
    nums = list(map(int, open("/input/" + name, "rb").read().split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    e_end = 3 + 3 * m
    for i in range(3, e_end, 3):
        adj[nums[i]].append((nums[i + 1], nums[i + 2]))
    qs = nums[e_end:e_end + 2 * q:2]
    qt = nums[e_end + 1:e_end + 2 * q:2]
    del nums

    ans = ["-1"] * q
    groups = {}
    for i, s in enumerate(qs):
        g = groups.get(s)
        if g is None:
            groups[s] = [i]
        else:
            g.append(i)

    INF = 10 ** 17
    # With many sources, allocating a fresh distance list of length n for
    # each one costs more than resetting only the nodes a search touched.
    reuse = len(groups) * n > 200000
    if reuse:
        dist = [INF] * n
        is_target = bytearray(n)
    push = heappush
    pop = heappop

    for s, idxs in groups.items():
        if not reuse:
            dist = [INF] * n
            is_target = bytearray(n)
        marked = []
        for i in idxs:
            t = qt[i]
            if t != s and not is_target[t]:
                is_target[t] = 1
                marked.append(t)
        remaining = len(marked)
        touched = None
        if remaining and adj[s]:
            dist[s] = 0
            heap = [(0, s)]
            if reuse:
                touched = [s]
                while heap:
                    d, u = pop(heap)
                    if d != dist[u]:
                        continue
                    if is_target[u]:
                        is_target[u] = 0
                        remaining -= 1
                        if not remaining:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        old = dist[v]
                        if nd < old:
                            if old == INF:
                                touched.append(v)
                            dist[v] = nd
                            push(heap, (nd, v))
            else:
                while heap:
                    d, u = pop(heap)
                    if d != dist[u]:
                        continue
                    if is_target[u]:
                        is_target[u] = 0
                        remaining -= 1
                        if not remaining:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if nd < dist[v]:
                            dist[v] = nd
                            push(heap, (nd, v))
        if len(idxs) > 2 * len(marked) + 8:
            # Many repeated pairs: convert each distinct answer once.
            cache = {s: "0"}
            for t in marked:
                d = dist[t]
                cache[t] = "-1" if d == INF else str(d)
            get = cache.get
            for i in idxs:
                ans[i] = get(qt[i], "-1")
        else:
            for i in idxs:
                t = qt[i]
                if t == s:
                    ans[i] = "0"
                else:
                    d = dist[t]
                    if d != INF:
                        ans[i] = str(d)
        if reuse:
            for t in marked:
                is_target[t] = 0
            if touched is not None:
                for v in touched:
                    dist[v] = INF
            else:
                dist[s] = INF

    open("/output/" + name[:-2] + "out", "w").write("\n".join(ans))


main()
