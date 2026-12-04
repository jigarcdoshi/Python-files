class Solution(object):
    def solve(self, board):
        rows = len(board)
        col = len(board[0])

        def doDFS(r, c):
            if r < 0 or c < 0 or r >= rows or c >= col:
                return
            board[r][c] = "*"
            if r > 0 and board[r-1][c] == "O":
                doDFS(r-1, c)
            if r < rows-1 and board[r+1][c] == "O":
                doDFS(r+1, c)
            if c > 0 and board[r][c-1] == "O":
                doDFS(r, c-1)
            if c < col-1 and board[r][c+1] == "O":
                doDFS(r, c+1)
            

        for i in range(0, rows):
            if board[i][0] == "O":
                doDFS(i,0)
            if board[i][col-1] == "O":
                doDFS(i, col-1)
        
        for i in range(0, col):
            if board[0][i] == "O":
                doDFS(0, i)
            if board[rows-1][i] == "O":
                doDFS(rows-1, i)
        
        for i in range(0, rows):
           for j in range(0, col):
               if board[i][j] == "*":
                   board[i][j] = "O"
               else:
                   board[i][j] = "X"


        print(board)





graph = [list(s) for s in ['XXXX','XOOX', 'XXOX', 'XOXX'] ]
sol = Solution()
sol.solve(graph)