class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n = len(grid)
        m = len(grid[0])
        queue = deque()
        for i in range(0, len(grid)):
            for j in range(0, len(grid[i])):
                if grid[i][j] == 0:
                    queue.append((i,j))
    

        while queue:
            i,j = queue.popleft()
            dirs = [(0,1), (1,0), (-1,0), (0,-1)]

            for dx, dy in dirs:
                x,y = i+dx, j+dy
                if 0<=x<n and 0<=y<m and grid[x][y] == 2147483647:
                    grid[x][y] = grid[i][j] + 1
                    queue.append((x,y))
            