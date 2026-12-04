import unittest
class Solution(object):
    def sortColors(self, nums):
        if not len(nums):
            return []
        l, r, cur = 0, len(nums) - 1, 0
        while cur <= r:
            if cur > l and nums[cur] == 0:
                nums[l], nums[cur] = nums[cur], nums[l]
                l += 1
            elif nums[cur] == 2:
                nums[r], nums[cur] = nums[cur], nums[r]
                r -= 1
            else:
                cur += 1
        return nums
                
class TestSolution(unittest.TestCase):
    def test_sortColors(self):
        arrays = [[2,1,0], [2,0,2,1,1,0]]
        results = [[0,1,2], [0,0,1,1,2,2]]
        for i, arr in enumerate(arrays):
            sol = Solution()
            result = sol.sortColors(arr)
            self.assertEqual(result, results[i])


if __name__ == '__main__': unittest.main()