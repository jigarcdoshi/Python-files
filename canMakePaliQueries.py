# import unittest
from collections import Counter
from collections import defaultdict
class Solution(object):
    def canMakePaliQueries(self, s, queries):
        def isPalindromeWithReplacement(ss, k):
            c = Counter(ss)
            # print(c)
            count = 0
            n = len(ss)
            if n == 1:
                return True
            else:
                for kk,v in c.items():
                    if v %2 != 0:
                        count+=1
                if count > 2*k+1:
                    return False
                else:
                    return True
        res = []
        for q in queries:
            res.append(isPalindromeWithReplacement(s[q[0]:q[1]+1], q[2]))
        return res

    def arrayNesting(self, nums):
        visited = [0]*len(nums)
        d = defaultdict(list)
        for i, v in enumerate(nums):
            if visited[i]:
                continue
            j=i
            while not visited[j]:
                visited[j]=1
                d[i].append(nums[j])
                j=nums[j]

        print(d)
        maxl = 0
        for i,v in d.items():
            maxl = max(maxl, len(v))
        return maxl 
            
sol = Solution()
# print(sol.canMakePaliQueries("pqtadspgvinafefk",[[1,14,5],[14,15,1],[15,15,1]]))
# print( sol.canMakePaliQueries("hunu",[[1,1,1],[2,3,0],[3,3,1],[0,3,2],[1,3,3],[2,3,1],[3,3,1],[0,3,0],[1,1,1],[2,3,0],[3,3,1],[0,3,1],[1,1,1]]))
# [true,false,true,true,true,true,true,false,true,false,true,true,true]
print(sol.arrayNesting([5,4,0,3,1,6,2]))

# class TestSolution(unittest.TestCase):
#     def test_function(self):
#         inputS = ["abcda"]
#         inputQ = [[3,3,0],[1,2,0],[0,3,1],[0,3,2],[0,4,1]]
#         results = [[True,False,False,True,True]]
#         sol = Solution()
#         for i, inp in enumerate(inputS):
#             res = sol.canMakePaliQueries(s = inputS[i], queries = inputsQ[i])
#             self.assertEqual(results[i], res)

# if __name__ == '__main__':unittest.main()