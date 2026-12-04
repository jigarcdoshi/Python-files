from collections import deque
from collections import defaultdict
import sys
MIN = -sys.maxsize-1

class Solution(object):
    def numOfMinutes(self, n, headID, manager, informTime):
        # d = deque()
        # sumtime = 0
        # d.append(headID)
        # while len(d):
        #     time = 0
        #     for i in range(len(d)):
        #         curr = d.popleft()
        #         for j, v in enumerate(manager):
        #             if v == curr:  
        #                 time = max(time, informTime[curr])
        #                 d.append(j)
        #     sumtime += time
        # return sumtime
        graph = defaultdict(list)
        head = manager.index(-1)
        for emp,man in enumerate(manager):
            graph[man].append(emp)
        q = deque()
        q.append((head,0))
        maxT=0
        while q:
            for i in range(len(q)):
                emp,t = q.popleft()
                maxT=max(maxT, t)
                for nei in graph[emp]:
                    neiT=informTime[emp]+t
                    q.append((nei,neiT))
        return maxT
            
sol = Solution()
# print(sol.numOfMinutes(7, 6, [1,2,3,4,5,6,-1], [0,6,5,4,3,2,1] ))
# print(sol.numOfMinutes(4, 2, [3,3,-1, 2], [0,0,162,914] ))
# print(sol.numOfMinutes(6, 2, [2,2,-1,2,2,2], [0,0,1,0,0,0] ))
# print(sol.numOfMinutes(15, 0, [-1,0,0,1,1,2,2,3,3,4,4,5,5,6,6],[1,1,1,1,1,1,1,0,0,0,0,0,0,0,0]))
print(sol.numOfMinutes(11, 4, [5,9,6,10,-1,8,9,1,9,3,4], [0,213,0,253,686,170,975,0,261,309,337]))