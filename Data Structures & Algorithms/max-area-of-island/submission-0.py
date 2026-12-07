class Solution:
    def dfs(self, grid, i, j, n, m, area):
        if i<0 or j<0 or i>=n or j>=m or grid[i][j] == 0:
            return area
        
        grid[i][j] = 0
        area+=1

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        for x,y in directions:
            area = self.dfs(grid, i+x, j+y, n,m,area)
        return area

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        maxArea = 0
        for i in range(n):
            for j in range(m):
                area = self.dfs(grid, i, j, n, m, 0)
                maxArea = max(maxArea, area)

        return maxArea