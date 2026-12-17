class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = collections.defaultdict(list)
        for u,v,w in times:
            graph[u].append((v,w))
        seen = set()
        h =[(0, k)] # [(distance_from_start, node)]
        t = 0

        while h:
            dist, node = heapq.heappop(h)
            if node in seen:
                continue
            t = max(t, dist)
            seen.add(node)

            for nxt, d in graph[node]:
                if nxt not in seen:
                    heapq.heappush(h, (d+dist, nxt))
        return t if len(seen)==n else -1