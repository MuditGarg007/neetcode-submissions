class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # edge -> (wt, src, dst)
        n = len(points)
        pq = []
        for i in range(n):
            for j in range(i+1, n):
                x1, y1 = points[i]
                x2, y2 = points[j]
                d = abs(x1-x2) + abs(y1-y2)
                heapq.heappush(pq, (d, (x1, y1), (x2, y2)))

        par = {}
        for i in range(n):
            x, y = points[i]
            par[(x,y)] = (x,y)

        def find(point):
            if par[point] == point:
                return point
            par[point] = find(par[point])
            return par[point]

        def union(p1, p2):
            par1 = find(p1)
            par2 = find(p2)
            par[par2] = par1
        
        def kruskal():
            cost = 0
            edges_used = 0
            while pq and edges_used < n-1:
                d, u, v = heapq.heappop(pq)

                if find(u) == find(v):
                    continue
                edges_used += 1
                cost+=d
                union(u, v)
            return cost
        return kruskal()

                
