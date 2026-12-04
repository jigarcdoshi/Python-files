class Solution(object):
    def combinationSum(self, candidates, target):
        candidates= sorted(candidates)
        sol = []
        combination = []
        i=0
        def dfs(curr_comb, curr_sum, j):
            if curr_sum == target:
                sol.append(curr_comb.copy())
            elif curr_sum < target:
                for i in range(j, len(candidates)):
                    curr_comb.append(candidates[i])
                    dfs(curr_comb, curr_sum + candidates[i], i)
                    curr_comb.pop()
        dfs([], 0, 0)
        return sol

sol = Solution()
print(sol.combinationSum([2,3,5,7], 7))




