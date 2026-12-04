class Solution(object):
    def numIslands(self, grid):
        count = 0
        if not len(grid):
            return count
        rows = len(grid)
        cols= len(grid[0])

        def findisland(r, c):
            if not grid[r][c]:
                return
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return
            grid[r][c] = 0
            findisland(r-1, c)
            findisland(r+1, c)
            findisland(r,c-1)
            findisland(r,c+1) 

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]:
                    count+=1
                    findisland(r,c)

        return count

sol = Solution()
print(sol.numIslands([[1,1,1,1,0],
                      [1,1,0,0,0],
                      [1,1,0,1,0],
                      [0,0,0,0,0]
                    ]))
