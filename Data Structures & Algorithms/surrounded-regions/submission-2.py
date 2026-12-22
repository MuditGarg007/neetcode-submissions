class Solution:
    def dfs(self, board, i, j, n, m):
        if i<0 or j<0 or i>=n or j>=m:
            return
        
        board[i][j] = '#'

        dirs = [(0,1), (1,0), (-1,0), (0,-1)]

        for dx, dy in dirs:
            x = i+dx
            y = j+dy
            if 0<=x<n and 0<=y<m and board[x][y] == 'O':
                self.dfs(board, x, y, n, m)
        

        

    def solve(self, board: List[List[str]]) -> None:
        n = len(board)
        m = len(board[0])
        
        for i in range(n):
            if board[i][0] == 'O':
                self.dfs(board, i, 0, n, m)
            if board[i][m-1] == 'O':
                self.dfs(board, i, m-1, n, m)
        
        for j in range(m):
            if board[0][j] == 'O':
                self.dfs(board, 0, j, n, m)
            if board[n-1][j] == 'O':
                self.dfs(board, n-1, j, n, m)

        for i in range(n):
            for j in range(m):
                if board[i][j] == '#':
                    board[i][j] = 'O'
                elif board[i][j] == 'O':
                    board[i][j] = 'X'

