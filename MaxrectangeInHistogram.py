from collections import deque
class Solution(object):
    def largestRectangleArea(self, heights):
        l = len(heights)
        area = 0 
        maxarea=0
        stack = [0]
        for i in range(1, l+1):
            if i == l:
                top = stack.pop()
                while len(stack):
                    currstacktop = stack.pop()
                    stack.append(currstacktop)
                    area = heights[top]*(i - currstacktop - 1)
                    maxarea = max(area, maxarea)
                    top = stack.pop()
                if not len(stack):
                    area = heights[top]*i
                    maxarea = max(area, maxarea)
            else:
                currstacktop = stack.pop()
                stack.append(currstacktop)
                if heights[i] < heights[currstacktop]:
                    while heights[i] < heights[currstacktop] and len(stack):
                        top = stack.pop()
                        if not len(stack):
                            area = heights[top]*i
                            maxarea = max(area, maxarea)
                        else:
                            currstacktop = stack.pop()
                            stack.append(currstacktop)
                            area = heights[top]*(i - currstacktop - 1)
                            maxarea = max(area, maxarea) 
                stack.append(i)
        return maxarea


sol = Solution()
print(sol.largestRectangleArea([2,1,5,6,2,3]))