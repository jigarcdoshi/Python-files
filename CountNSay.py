class Solution(object):
    def evaluate(self, s):
        print(f"evaluating {s}")
        count, i, res = 1, 0, ""
        while i < len(s)-1:
            if s[i] == s[i+1]:
                count = count+1
            else:
                res += str(count)+s[i]
                count = 1
            i+=1
        res += str(count)+s[i]
        return res

    def countAndSay(self, n):
        res = "1"
        for j in range(n-1):
            res = self.evaluate(res)
        return res



#5 111221
#6 312211

sol = Solution()
print(sol.countAndSay(6))