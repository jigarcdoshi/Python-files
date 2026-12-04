from email.policy import default


class Solution(object):
    def permuteUnique(self, nums):
        result = []
        def dfs(combination, j):
            if len(combination) == len(nums):
                values = [nums[i] for i in combination]
                if values not in result:           
                    result.append(values)
                return
            else:
                for i in range(0, len(nums)):
                    if i not in combination:
                        dfs(combination+[i], i+1)
                
        dfs([], 0)
        return result  


#1  1 3 
#13 

sol = Solution()
print(sol.permuteUnique([1,1,2]))


result = [[1,2,3], [2,1,3]]
combination = [2,1,3]
#print( [i for i in result if i == combination] )

from collections import defaultdict, deque
def minimumWindowSubString(s, t): 
    if len(t) > len(s): 
        return ""
    if s == t: 
        return s
    dict_t = defaultdict(int)
    dict_s = defaultdict(int) 

    for i in t: 
        dict_t[i]+=1 
    
    def allElementsEqual(dict_s, dict_t):
        for i in dict_t: 
            if dict_s[i] < dict_t[i]: 
                return False 
        return True

    
    start = 0 
    if start == len(s):
        return ""
    minlen = float("inf")
    res = ""
    for end in range(len(s)): 
        dict_s[s[end]] += 1
        if s[end] in dict_t:
            while len(dict_s) >= len(dict_t) and allElementsEqual(dict_s, dict_t):
                if end-start+1 < minlen:
                    minlen = end-start+1
                    res = s[start:end+1]
                dict_s[s[start]]-=1 
                start+=1
                while start < end and s[start] not in  dict_t: 
                    dict_s[s[start]] -= 1
                    start += 1 
    return res

print( minimumWindowSubString("ADOBECODEBANC", "ABC") )
            