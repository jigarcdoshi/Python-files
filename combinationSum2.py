class Solution(object):
    def combinationSum2(self, candidates, target):
        result = []
        candidates = sorted(candidates)
        newcandidates = [i for i in candidates if i <= target]

        def dfs(curr_comb, curr_sum, j, depth):
            if curr_sum == target:
                if curr_comb not in result:
                    result.append(curr_comb.copy())
                    print(result, depth)
                return
            if curr_sum < target:
                print("sum < target --> will go down")
                for i in range(j, len(newcandidates)):
                    print(f"going right checking {i}")
                    curr_comb.append(newcandidates[i])
                    dfs(curr_comb, curr_sum + newcandidates[i], i+1, depth+1 )
                    curr_comb.pop()
        dfs([], 0, 0,0)
        return result


sol = Solution()
print(sol.combinationSum2([10,1,2,7,6,1,5], 7))
#print(sol.combinationSum2([2,5,2,1,2], 5))