from collections import defaultdict

class Solution(object):
    def combine(self, n, k):
        ans = []
        nums = [i for i in range(1, n+1)]
        def dfs(combination, depth, j):
            if depth == k:
                if not (sorted(combination) in ans):
                    ans.append(sorted(combination).copy())
                    return
            else:
                for i in range(j,len(nums)):
                    dfs(combination+[nums[i]], depth+1, i+1)
                
        dfs([], 0, 0)
        return ans

    def findPairs(self, nums, k):
        d = defaultdict(int)
        for i in nums:
            d[i]+=1
        result = set() 
        if k == 0:
            for i in d:
                if d[i] > 1:
                    result.add(i)
        else:        
            for n in nums:
                up = n+k
                down = n-k
                if up in d:
                    result.add((n, up))
                if down in d:
                    result.add((down, n))
            print(result)
        return len(result)

    
sol = Solution()
print(sol.combine(4, 2))
 
print(sol.findPairs([1,3,2,5,4, 1,4, 2], 3))