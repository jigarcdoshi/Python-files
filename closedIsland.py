class Solution(object):
    def closedIsland(self, grid):
        rows = len(grid)
        cols = len(grid[0])
        visited = []
        def isClosedIsland(r,c):
            if grid[r][c] == 1 or grid[r][c] == -1 :
                return True
            else:
                if r == 0 or r == rows-1 or c == 0 or c == cols-1:
                    return False
                else:
                    grid[r][c] = -1
                    up = isClosedIsland(r-1, c)
                    down = isClosedIsland(r+1, c)
                    left = isClosedIsland(r, c-1)
                    right = isClosedIsland(r, c+1)
                    return (up & down & left & right) 

        count = 0
        for r in range(rows):
            for c in range(cols):
                    if grid[r][c] == 0:
                        if isClosedIsland(r,c):
                            count+= 1

        return count

sol = Solution()

print(sol.closedIsland([
    [1,1,1,1,1,1,1,0],
    [1,0,0,0,0,1,1,0],
    [1,0,1,0,1,1,1,0],
    [1,0,0,0,0,1,0,1],
    [1,1,1,1,1,1,1,0]]))

print(sol.closedIsland([
    [1,1,1,1,1,1,1],
    [1,0,0,0,0,0,1],
    [1,0,1,1,1,0,1],
    [1,0,1,0,1,0,1],
    [1,0,1,1,1,0,1],
    [1,0,0,0,0,0,1],
    [1,1,1,1,1,1,1]]))