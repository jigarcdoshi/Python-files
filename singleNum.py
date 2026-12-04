class Solution(object):
    def singleNumber(self, nums):
        d = {}
        for i in nums:
            if i in d:
                d[i] += 1
                break
            else:
                d[i] = 1
        for keys, val in d.items():
            if val == 2:
                return keys

sol = Solution()
print(sol.singleNumber([1,3,4,2,2]))