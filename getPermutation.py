class Solution(object):
    def getPermutation(self, n, k):
        result = []
        nums = [i for i in range(1,n+1)]

        def dfs(permutation, j):
            if len(permutation) == len(nums):
                result.append(permutation)
                return
            else:
                for i in range(0,len(nums)):
                    if nums[i] not in permutation:
                        dfs(permutation+[nums[i]], i+1)

        dfs([],0)
        print("".join([str(i) for i in result[k-1]]))

sol = Solution()
sol.getPermutation(3, 2)