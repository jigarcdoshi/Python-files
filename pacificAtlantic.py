import unittest
class Solution(object):
    def pacificAtlantic(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        result = []
        atlantic = [ [ 0 for _ in range(cols) ] for _ in range(rows) ]
        pacific =  [ [ 0 for _ in range(cols) ] for _ in range(rows) ]

        def dfs(r, c, h, ocean):
            # exit condition
            if r < 0 or  c < 0 or  r >= rows or c >= cols:
                return 
            elif matrix[r][c] < h:
                return
            elif ocean[r][c] == 1:
                return
            # process cell 
            ocean[r][c] = 1
            h = matrix[r][c]
            
            #visit neighboring cells
            dfs(r+1, c, h, ocean)
            dfs(r-1, c, h, ocean)
            dfs(r, c+1, h, ocean)
            dfs(r, c-1, h, ocean)
            

        for r in range(rows):
            dfs(r, 0, -1, pacific)
            dfs(r, cols-1, -1, atlantic)

        for c in range(cols):
            dfs(0, c, -1, pacific)
            dfs(rows-1, c, -1, atlantic)
             
        for r in range(rows):
            for c in range(cols):
                if pacific[r][c] and atlantic[r][c]:
                    result.append([r,c])
        return result



class TestSolution(unittest.TestCase):
    def test_pacificAtlantic(self):
        # Pacific  ~    ~    ~    ~   ~ 
        matrix = [[ 1,   2,   2,   3,  5 ],
                 [ 3,   2,   3,   4,  4 ],
                 [ 2,   4,   5,   3,  1 ],
                 [ 6,   7,   1,   4,  5 ],
                 [ 5,   1,   1,   2,  4 ]]
            #      *    *     *   *   *   Atlantic
        sol = Solution()
        res = sol.pacificAtlantic(matrix)
        print(res)
        result = [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
        self.assertEqual(res, result)

if __name__ == '__main__':unittest.main()