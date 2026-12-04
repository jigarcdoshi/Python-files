import unittest
from collections import deque

class Solution(object):
    def intersection(self, intervals):
        union = []
        intersection = []
        intervals = sorted(intervals)
        d = deque()
        for i in intervals:
            d.append(i)

        while len(d) > 1:
            x1,y1 = d.popleft()
            x2,y2 = d.popleft()

            if y1 < x2 or y2 < x1:
                d.appendleft(x2,y2)
                union.append((x1,y1))
            else:
                x3,y3 = min(x1,x2), max(y1,y2)
                d.appendleft(x3,y3)
                intersection.append((max(x1,x2), min(y1,y2))
        if len(d):
            union.append(d.pop())
        return union[::-1]
    

class TestSolution(unittest.TestCase):
    def test_solution(self):
        inputs = []
        results = [] 
        sol = Solution()

        for i, inp in enumerate(inputs):
            res = sol.function_name(inp)
            self.assertEqual(res, results[i])

if __name__ == "__main__": unittest.main()