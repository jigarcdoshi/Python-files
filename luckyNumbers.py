import unittest
from collections import Counter
class Solution(object):
    def luckyNumbers(self, matrix):
        result = []
        rows = len(matrix)
        cols = len(matrix[0])
        for i in range(rows):
            max_n = float("inf")*-1
            min_n = float("inf")
            min_index = -1 
            for k in range(cols):
                if matrix[i][k] <= min_n:
                    min_n = matrix[i][k]
                    min_index = k
            for j in range(rows):
                if matrix[j][min_index] > max_n:
                    max_n = matrix[j][min_index]
            if max_n == min_n:
                result.append(min_n)    
        return (result)

    def transpose(self, A):
        rows = len(A)
        cols = len(A[0])
        B = []
        print( [[row[col] for row in A] for col in range(len(A[0]))] )
        for c in range(cols):
            B.append([])
            for r in range(rows):
                B[c].append(A[r][c])
        return B

    def spiralOrder(self, A):
        rows = len(A)
        cols = len(A[0])
        visited = [[0 for col in range(cols)] for r in range(rows)]
        count = [0]
        result = [] 
        def spiral_helper(minr, minc, maxr, maxc):
            if count[0] >= rows*cols:
                return
            c = minc
            r = minr
            while c <= maxc and not visited[r][c]:
                result.append(A[r][c])
                count[0]+=1
                visited[r][c] = 1
                c+=1
            c-=1
            r = minr+1            
            while r <= maxr and not visited[r][c]:
                count[0]+=1
                result.append(A[r][c])
                visited[r][c] = 1
                r+=1
            r-=1
            c-=1
            while c >= minc and not visited[r][c]:
                count[0]+=1
                result.append(A[r][c])
                visited[r][c] = 1
                c-=1
            c+=1
            r-=1
            while r > minr and not visited[r][c]:
                count[0]+=1
                result.append(A[r][c])
                visited[r][c] = 1
                r-=1
            spiral_helper(minr+1, minc+1, maxr-1, maxc-1)
        spiral_helper(0, 0, rows-1, cols-1)
        return result

    def maxNumberOfFamilies(self, n, reservedSeats):
        matrix = [ [1 for j in range(10)] for i in range(n) ]
        for r,c in reservedSeats:
            matrix[r-1][c-1] = 0
        # print(matrix)
        result = 0
        for r in range(n):
            for c in range(10):
                if not matrix[r][c]:
                    continue
                temp = matrix[r][c:c+4]
                if c+3 <= 9 and (c == 1 or c == 3 or c == 5) and sum(temp) == 4:
                    result+=1
                    matrix[r][c:c+4] = [result,result,result,result]
                    
        # print(matrix)
        return result

    def minSetSize(self, arr):
        l = len(arr)
        c = Counter(arr)
        d = c.most_common(len(c))
        summ,result = 0, set() 
        for j,v in d:
            summ +=v
            result.add(j)
            if summ < l//2:
                continue
            else:
                break
        return len(result)


import unittest
class TestLuckyNumbers(unittest.TestCase):
    def test_minSet(self):
        arr = [3,3,3,3,5,5,5,2,2,7]
        sol = Solution()
        result = sol.minSetSize(arr)
        self.assertEqual(result, 2)

    # def test_luckNumbers(self):
    #     sol=Solution()    
    #     matrix = [[1,10,4,2],[9,3,8,7],[15,16,17,12]]
    #     result = sol.luckyNumbers(matrix)
    #     self.assertEqual(result, [12])

    # def test_transpose(self):
    #     A = [[1,2,3],[4,5,6]]
    #     B = [[1,4],[2,5],[3,6]]
    #     sol = Solution()
    #     result = sol.transpose(A)
    #     self.assertEqual(result, B)

    # def test_spiral(self):
    #     A = [[1, 2, 3, 4],
    #          [5, 6, 7, 8],
    #          [9,10,11,12]
    #         ]
    #     B = [1,2,3,4,8,12,11,10,9,5,6,7]
    #     sol = Solution()
    #     result = sol.spiralOrder(A)
    #     self.assertEqual(result, B)

    # def test_families(self):
    #     n = 494
    #     reservedSeats = []
    #     sol = Solution()
    #     result = sol.maxNumberOfFamilies(n, reservedSeats)
    #     self.assertEqual(result, 109)

if __name__ == '__main__': unittest.main()
        
# sol = Solution()
# print(sol.luckyNumbers([[1,10,4,2],
#          [9,3,8,7],
#          [15,16,17,12]
#          ]))