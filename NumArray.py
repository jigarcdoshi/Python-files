
class NumArray(object):
    
    def __init__(self, nums):
        rows = len(nums)
        cols = len(nums)
        self.grid = [[0 for c in range(cols)] for r in range(rows)]

        for r in range(rows):
            for c in range(r, cols):
                if r==c:
                    self.grid[r][c] = nums[r]
                else:
                    self.grid[r][c] = nums[c] + self.grid[r][c-1]
        print(self.grid)

    def sumRange(self, i, j):
        return self.grid[i][j]


nums = [-2, 0, 3, -5, 2, -1]
obj = NumArray(nums)
print(obj.sumRange(2,5)) 