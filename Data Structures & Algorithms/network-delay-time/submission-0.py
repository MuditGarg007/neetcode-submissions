class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)

        for u, v, t in times:
            adj[u].append((t, v))

        dist = [float('inf')] * (n+1)
        dist[k] = 0
        heap = [(0, k)]

        while heap:
            d, u = heapq.heappop(heap)
            if d>dist[u]:
                continue
            for t, v in adj[u]:
                if dist[u] + t < dist[v]:
                    dist[v] = dist[u] + t
                    heapq.heappush(heap, (dist[v], v))


        return max(dist[1:]) if float('inf') not in dist[1:] else -1

        
