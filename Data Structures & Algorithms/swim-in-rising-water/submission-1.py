class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        pq = [(grid[0][0], 0, 0)]
        n = len(grid)
        m = len(grid[0])
        vis = set()

        while pq:
            mx, i, j = heapq.heappop(pq)
            if i == n-1 and j == m-1:
                return max(mx, grid[i][j])
            if (i,j) in vis:
                continue
            vis.add((i, j))
            dirs = [(0,1), (1, 0), (0, -1), (-1, 0)]
            for dx, dy in dirs:
                x = i + dx
                y = j + dy

                if 0<=x<n and 0<=y<m and (x, y) not in vis:
                    heapq.heappush(pq, (max(mx, grid[x][y]),x,y))
        return -1