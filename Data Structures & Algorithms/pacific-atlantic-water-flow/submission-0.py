class Solution:

    def dfs(self, heights, ocean, n,m, i, j, prev):
        if i<0 or j<0 or i>=n or j>=m:
            return

        if (i,j) in ocean:
            return

        if heights[i][j] >= prev:
            ocean.add((i,j))
            dirs = [(0,1), (1,0), (-1,0), (0,-1)]
            for dx, dy in dirs:
                x = i+dx
                y = j+dy
                self.dfs(heights, ocean,n,m,x,y,heights[i][j])
        
        
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()

        n = len(heights)
        m = len(heights[0])

        # Pacific
        # top to bottom
        for j in range(0, m):
            self.dfs(heights, pacific, n,m, 0, j, 0)

        # left to right
        for i in range(0, n):
            self.dfs(heights, pacific,n,m, i, 0, 0)

        # Atlantic 
        # bottom to top
        for j in range(0, m):
            self.dfs(heights, atlantic,n,m, n-1, j, 0)

        # right to left
        for i in range(0, n):
            self.dfs(heights, atlantic,n,m, i, m-1, 0)

        # find common
        res = []
        for i,j in pacific:
            if (i,j) in atlantic:
                res.append([i,j])

        return res