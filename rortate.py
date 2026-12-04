class Solution(object):
    def rotate(self, matrix):
        rows = len(matrix)
        columns = len(matrix[0]) 
        for r in range(0, rows):
            for c in range(r, columns):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
        
        for row in matrix:
            row = row.reverse()

        return matrix


sol = Solution()
print(sol.rotate([
  [1,2,3],
  [4,5,6],
  [7,8,9]
],))


