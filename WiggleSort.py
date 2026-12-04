import unittest

class Solution(object):
    def wiggleSort(self, nums):
        if not len(nums):
            return []
        nums = sorted(nums)
        i = 1
        l = len(nums)
        while i < l-1:
            nums[i], nums[i+1] = nums[i+1], nums[i]
            i+=2
        return nums

class TestSolution(unittest.TestCase):
    def test_wiggleSort(self):
        inputs = [[], [3,5,2,1,6,4]]
        expectedresults = [[], [1,3,2,5,4,6]]
        for i, inp in enumerate(inputs):
            sol = Solution()
            result = sol.wiggleSort(inp)
            self.assertEqual(result, expectedresults[i])
    
if __name__ == '__main__': unittest.main()
