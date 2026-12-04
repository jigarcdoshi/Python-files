
class Solution(object):
    def maxScore(self, s):
        maxSum = float("-inf")
        slist = [int(i) for i in s]

        for i in range(1, len(slist)):
            leftSum = i - sum(slist[:i])
            rightSum = sum(slist[i:])
            summ = leftSum + rightSum
            if maxSum < summ:
                maxSum = summ
        return maxSum

sol = Solution()
print(sol.maxScore(s = "011101"))