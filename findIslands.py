class Solution(object):
    def numIslands(self, grid):
        count = 0
        def doBFS(i, j, row):
            if i < 0 or i >= len(grid) or j < 0 or j >= len(row) or grid[i][j] == '0':
                return
            grid[i][j] = "0"
            doBFS(i-1, j, row) #up
            doBFS(i+1, j, row) #down 
            doBFS(i, j-1, row) #left
            doBFS(i, j+1, row) #right

        for i, row in enumerate(grid):
            for j in range(len(row)):
                if grid[i][j] == '1':
                    count +=1 
                    doBFS(i,j, row)
        return count        
        



sol = Solution()
print(sol.numIslands([["1","1","1","1","0"],
                     ["1","1","0","1","0"],
                     ["1","1","0","0","0"],
                     ["0","0","0","0","0"]]))