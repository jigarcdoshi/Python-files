import unittest
from collections import defaultdict

class Solution(object):
    def customSortString(self, S, T):
        pattern = S 
        string = T
        res = "" 
        if not pattern or not len(pattern):
            return T
        d1 = defaultdict(int)
        d2 = defaultdict(int)
        for i in string:
            if i not in pattern:
                d2[i]+=1
            else:
                d1[i]+=1
            
        
        for j in pattern:
            for k in range(d1[j]):
                res+=j

        for j in d2:
            for k in range(d2[j]):
                res+=j

        return res




class TestSolution(unittest.TestCase):
    def testCustomSortString(self):
        inputs = [("exv","xwvee"), ("cba", "abcd"), ("", "abcd"), ("bca", "abc"), ("bxyzca", "abcabcabc"), ("wcyuogmlrdfphitxjakqvzbnes", "jcdokai")]
        results = ["eexvw" ,"cbad", "abcd", "bca", "bbbcccaaa", "codijak"]
        sol = Solution()
        for i, inp in enumerate(inputs):
            res = sol.customSortString(inp[0], inp[1])
            self.assertEqual(res, results[i])


if __name__ == '__main__':unittest.main()



