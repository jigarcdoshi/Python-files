from collections import deque
class Solution(object):
    def numEnclaves(self, A):
        if not len(A):
            return 0
        def visit(r,j):
            A[r][j] = 0
            if  r-1 >= 0 and r-1 < m and j >= 0 and j < n and A[r-1][j]: 
                visit(r-1,j)
            if  r+1 >= 0 and r+1 < m and j >= 0 and j < n and A[r+1][j]: 
                visit(r+1,j)
            if  r >= 0 and r < m and j-1 >= 0 and j-1 < n and A[r][j-1]: 
                visit(r,j-1)
            if  r >= 0 and r < m and j+1 >= 0 and j+1 < n and A[r][j+1]: 
                visit(r,j+1)
        m, n = len(A), len(A[0])
        for r in range(m):
            for j in range(n):
                if A[r][j] and (r == 0 or r == m-1 or j == 0 or j == n-1):
                    visit(r,j)
               
        return sum(sum(row) for row in A)
                

sol = Solution()
print(sol.numEnclaves([[0,0,0,1,1,1,0,1,0,0],[1,1,0,0,0,1,0,1,1,1],[0,0,0,1,1,1,0,1,0,0],[0,1,1,0,0,0,1,0,1,0],[0,1,1,1,1,1,0,0,1,0],[0,0,1,0,1,1,1,1,0,1],[0,1,1,0,0,0,1,1,1,1],[0,0,1,0,0,1,0,1,0,1],[1,0,1,0,1,1,0,0,0,0],[0,0,0,0,1,1,0,0,0,1]]))