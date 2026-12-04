import unittest

class Solution(object):
    def mergeSortedArrays(self, nums1,m, nums2, n):
        if not n:
            return nums1
        if not m:
            nums1 = []
            for i in nums2:
                nums1.append(i)
                return nums1
            
        l1 = len(nums1)
        s1 = m-1
        s2 = n-1 
        s3 = l1-1 
        while s3 >= 0:
            if s2 >= 0 and s1 >= 0 and nums2[s2] >= nums1[s1]:
                nums1[s3] = nums2[s2]
                s2-=1
            else:
                nums1[s3] = nums1[s1]
                s1-=1
            s3-=1
        return nums1

sol = Solution()
print(sol.mergeSortedArrays([0], 0, [1], 1))


# class TestSolution(unittest.TestCase):
#     def test_mergeSortedArrays(self):
#         inputs = [([1,2,3,0,0,0],[2,5,6]), ]
#         expectedresult = [[1,2,2,3,5,6]]
#         for i, inp in enumerate(inputs):
#             sol = Solution()
#             print(inp[0], inp[1])
#             result = sol.mergeSortedArrays(inp[0], inp[1])
#             self.assertEqual(result, expectedresult[i])

# if __name__ == '__main__':unittest.main()
