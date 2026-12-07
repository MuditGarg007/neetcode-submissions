class Solution:
    def util(self, grid, i, j, n,m):
        if i<0 or j<0 or i>=n or j>=m or grid[i][j] == '0':
            return

        grid[i][j] = '0'
        self.util(grid, i+1, j, n, m)
        self.util(grid, i-1, j, n, m)
        self.util(grid, i, j+1, n, m)
        self.util(grid, i, j-1, n, m)


    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        count = 0

        for i in range(n):
            for j in range(m):
                if grid[i][j] == '1':
                    count+=1
                    self.util(grid, i, j, n, m)

        return count