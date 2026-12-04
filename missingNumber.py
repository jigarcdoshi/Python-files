import unittest

class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        if not n:
            return None
        if n == 1:
            if nums[0] != 1:
                return None
            else:
                return 0
        whatSumShouldbe = n*(n+1)//2
        summ = sum(nums)
        return (whatSumShouldbe - summ)
        
class TestSolution(unittest.TestCase):
    def test_missingNumber(self):
        inputs = [[],    [0],  [1], [2], [3,0,1], [9,6,4,2,3,5,7,0,1]  ]
        results = [None, None,  0,  None,      2,       8 ]
        sol = Solution()
        for i, inp in enumerate(inputs):
            res = sol.missingNumber(inp)
            self.assertEqual(res,results[i])

if __name__ == '__main__':unittest.main()