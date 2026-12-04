class Solution(object):
    def generateParenthesis(self, n):
        numleft = numright = n 
        currstr = ""
        result= []
        self.generateParenthesisHelper(numleft, numright, currstr, result)
        return result
    
    def generateParenthesisHelper(self, numleft, numright, currstr, result):
        if numleft ==0 and numright == 0:
            result.append(currstr)
            return
        if numleft > 0:
            self.generateParenthesisHelper(numleft-1, numright, currstr+"(", result)
        if numleft < numright:
            self.generateParenthesisHelper(numleft, numright-1, currstr+")", result)

sol = Solution()
print(sol.generateParenthesis(3))
