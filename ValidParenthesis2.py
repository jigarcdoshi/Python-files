import unittest

class Solution(object):
    def validParenthesis(self, s):
        res = ""
        if s == None or len(s) == 0:
            return res
        s = list(s)
        openBrackets = []
        closeBrackets = []
        for i,c in enumerate(s):
            if c == '(':
                openBrackets.append(i)
            elif c == ')':
                if not len(openBrackets):
                    #  this is extra closing, we need to remove it
                    closeBrackets.append(i)
                else:
                    openBrackets.pop()
        # at the end we expect stack to be empty, but if it is not
        # thats the extra opening bracket and we need to remove it
        number = len(openBrackets) + len(closeBrackets)
        # we will have to remove these many brackets and the positions are along with it
        for i,v in enumerate(s):
            if i in openBrackets or i in closeBrackets:
                continue
            else:
                res += v    
        print(res)
        return "".join(res)

class TestSolution(unittest.TestCase):
    def test_validParenthesis(self):
        inputs = [None,"", "lee(t(c)o)de)","))(("]
        expres = ["","", "lee(t(c)o)de",""]
        for i, inp, in enumerate(inputs):
            sol = Solution()
            res = sol.validParenthesis(inp)
            self.assertEqual(res, expres[i])

if __name__ == '__main__':unittest.main()