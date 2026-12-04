import unittest

class Solution(object):
    def generate(self, numrows):
        res = [] 
        if numrows >= 1:
            res.append([1])
        if numrows >= 2:
            res.append([1,1])

        for i in range(3, numrows+1):
            temp = []
            for j in range(i):
                if j == 0 or j == i-1:
                    temp.append(1)
                else:
                    temp.append(res[i-2][j-1]+res[i-2][j])   
            res.append(temp)
        return res

sol = Solution()
print(sol.generate(9))


# class TestSolution(unittest.TestCase):
#     def test_solution(self):
#         inputs = []
#         expectedresult =[]

#         for i, inp in enumerate(inputs): 
#             sol = Solution()
#             result = sol.test_def(inp)
#             self.assertEqual(result, expectedresult[i])


# if __name__ == '__main__' : unittest.main()




