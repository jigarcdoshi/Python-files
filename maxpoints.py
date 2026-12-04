import sys
from collections import defaultdict

class Solution(object):
    def getslopeandintercept(self, p1, p2):
        x1, y1 = p1
        x2, y2 = p2 
        if x1 == x2: #vertical slope
            return float('inf'), x1
        slope = (y2-y1) / (x2-x1)
        yintercept = y2 - slope*x2
        return slope, yintercept 

    def maxPoints(self, points):
        if len(points) <= 2:
            return len(points)
        res = 0
        count= defaultdict(set)
        for i in range(0,len(points)):
            for j in range(i+1, len(points)):
                slope, yintercept = self.getslopeandintercept(points[i], points[j])
                count[(slope, yintercept)].add(i)
                count[(slope, yintercept)].add(j)
                res = max(res, len(count[(slope, yintercept)]))
        return res

sol = Solution()
print(sol.maxPoints([[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]]))