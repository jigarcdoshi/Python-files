# import unittest

class Solution(object):
    def removeComments(self, source):
        result = ""
        s = "^".join(source)
        res = ""
        i=0
        while i < len(s):
            if s[i:i+2] == "//":
                while i < len(s) and s[i]!="^":
                    i+=1
                res+="^"
            elif s[i:i+2]=="/*":
                i+=2
                while i < len(s) and ( s[i:i+2] != "*/"):
                    i+=1
                i+=1
            else:
                res+=s[i]
            i+=1
        
        print(res)
        result = [i for i in res.split("^") if len(i) ]
        return (result)

sol = Solution()
print(sol.removeComments(source = ["struct Node{", "    /*/ declare members;/**/", "    int size;", "    /**/int val;", "};"]))

# class TestSolution(unittest.TestCase):
#     def test_removeComments(self):
#         inputs = []
#         results = []
#         sol = Solution()
#         for i, inp in enumerate(inputs):
#             res = sol.removeComments(inp)
#             self.assertEqual(res, results[i])

# if __name__ == '__main__':unittest.main()