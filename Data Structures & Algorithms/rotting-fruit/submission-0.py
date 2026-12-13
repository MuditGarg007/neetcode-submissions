class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        rotten = []
        count = 0
        for i in range(0, len(grid)):
            for j in range(0, len(grid[i])):
                if grid[i][j] == 2 or grid[i][j] == 1:
                    count+=1
                if grid[i][j] == 2:
                    rotten.append((i,j))

        rotCount = len(rotten)
        time = 0
        
        while count!=rotCount:
            time+=1
            newRotten = []
            flag = False
            while rotten:
                i, j = rotten.pop()
                dirs = [(0,1), (1,0), (-1,0), (0,-1)]
                for x,y in dirs:
                    if i+x>=0 and i+x<n and j+y>=0 and j+y<m and grid[i+x][j+y] == 1:
                        flag = True
                        grid[i+x][j+y] = 2
                        newRotten.append((i+x, y+j))
            if not flag:
                return -1
            rotten = newRotten
            rotCount+=len(rotten)

        return time


        