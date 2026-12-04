
import collections
class Solution(object):
    def minWindow(self, s, t):
        if len(s) < len(t) or not len(s) or not(len(t)):
            return ""
        
        def allElementsPresent( s, t ):
            for i in t.keys() : 
                if (not s[i]) or (s[i] < t[i]):
                    return False
            return True 
        
        t_dic = collections.defaultdict(int)
        s_dic = collections.defaultdict(int)
        for i in t:
            t_dic[i] += 1 

        start = end = 0 
        res = []
        for start in range(len(s)-len(t)+1):
            if s[start] not in t_dic.keys(): 
                start+=1
                continue
    
            while end < len(s) and not allElementsPresent(s_dic, t_dic):
                if s[end] in t_dic:
                    s_dic[s[end]]+=1          
                end+=1
            if allElementsPresent(s_dic, t_dic):    
                s_dic[s[start]] -= 1
                r = s[start:end]
                if not len(res):
                    res.append(r)
                else:
                    if len(r) < len(res[0]):
                        res[0]=r
        return res[0]

    def minSubArrayLen(self, s, nums):
        if sum(nums) < s:
            return 0
        if max(nums) > s:
            return 1    
        start, end, l = 0, 1, len(nums)
        res = float("inf")
        while start < l-1 and end < l:
            if sum(nums[start:end+1]) < s:
                end+=1
            else:
                res = min(res, end-start+1)
                start+=1

        return res


    
    def maxSlidingWindow(self, nums, k):
        start = 0 
        end = k
        res = []
        while end < len(nums)+1:
            res.append(max(nums[start:end]))
            end+=1
            start+=1
        print(res)         
        return res 
            

sol = Solution()
# print(sol.minWindow(s = "ADOBECODEBANC", t = "ABC"))
# print(sol.minSubArrayLen(7, [2,3,1,2,4,3]))
print(sol.maxSlidingWindow( nums = [1,3,-1,-3,5,3,6,7], k = 3))