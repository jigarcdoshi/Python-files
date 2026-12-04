from functools import lru_cache
from heapq import heapify, heappush, heappop
from collections import OrderedDict, defaultdict, deque
def getMinMax( a, n):
    print(a)
    print(n)
    curr_max = float("inf")
    curr_min = float("inf")
    
    for i in a:
        curr_min = min(curr_min, i)
        curr_max = max(curr_max, i)
    return curr_min, curr_max
    
def countNumberOfIslands(grid):
    rows = len(grid)
    cols = len(grid[0])

    visited = [[0 for _ in range(cols)] for _ in range(rows)]
    count = 0 

    dr = [1, -1,  0, 0]
    dc = [0,  0, -1, 1]

    def dfs(r,c, area):
        for i in range(4):
            rr = r + dr[i]
            cc = c + dc[i]

            if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
                continue
            if visited[rr][cc]:
                continue
            if grid[rr][cc] == "0":
                continue
            visited[rr][cc] = 1
            area += 1 
            area = dfs(rr, cc, area)
        return area

    maxArea = 0 
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and not visited[r][c]:
                visited[r][c] = 1
                area = 1 
                count = count+1
                area = dfs(r,c, area)
                print(area)
                maxArea = max( area, maxArea)
    print(maxArea)
    return count

grid=   [
    ["1","1","1","1","0"],
    ["1","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","1"]
]

print(countNumberOfIslands(grid))


def connectSticks(sticks):
    h = heapify(sticks)
    total_cost = 0 

    while len(h)>1:
        l1 = heappop(h)
        l2 = heappop(h)
        cost = l1 + l2 
        heappush(h, cost)
        total_cost = total_cost+cost
    
    return total_cost

# Given a linked list, delete all nodes for which there exist atleast
# one bigger node in remaining list.
# e.g 9->8->7->4->5->6 => 9->8->7->6
            #    p   c    n
# prev -> 10 -> 7 -> 4 -> 5 -> 6 
       
# while n:
#     if n < c:
#         p = p.next  
#         c = c.next
#         n=n.next
#     else:
#         p.next=c.next
#         c = n
#         n=n.next
#         p=c


# 3 -> 1, 1, 1, 
#      1, 2 
#      2, 1 
     
#      1, 1, 1, 1,
#      2, 1, 1
#      1, 2, 1 
#      1, 1, 2 
#      2, 2
#      1, 3
#      3, 1 



# dp[1] = 0
# dp[2] = 1
# dp[3] = 3 
# dp[4] = 


def removeKDigits(num, k ):
    if k >= len(num):
        return 0 
    num = list(num)
    while k > 0: 
        i = 0
        l = len(num)
        found = False
        while (i+1 < l) and (not found):
            if int(num[i+1]) < int(num[i]):
                num = num[:i] + num[i+1:]
                found = True
            i+=1
        if not found:
            while k > 0:  
                num.pop()
                k=k-1
        k=k-1
    num = int("".join(num))
    return num


num = "12"
k = 1
print(removeKDigits(num, k))


import time


def UniquePaths(m,n):
    rows = m 
    cols = n 

    count = [0]

    dirr = [1, 0]
    dirc = [0, 1]
    def dfs(r, c, rows, cols, curr_path ):
        for i in range(2):
            rr = r+dirr[i]
            cc = c+dirc[i]
            if rr < 0 or cc < 0 or rr >= rows or cc >=cols:
                continue
            if rr == rows-1 and cc == cols-1:
                count[0]+=1
                # print(curr_path+[(rr,cc)])
                continue   
            dfs(rr,cc, rows, cols, curr_path+[(rr,cc)])


    dfs(0,0, rows, cols, [(0,0)])
    return count[0]

startTime = time.time()
print(UniquePaths(10,10))
endTime = time.time()
print(endTime - startTime)


class Solution(object):
    def uniquePaths(self, m, n):
        self.r_max = m-1
        self.c_max = n-1
        self.memo = dict()
        
        return self.check_path()
    
    def check_path(self, r=0,c=0):
        if r == self.r_max and c == self.c_max:
            return 1
        if r > self.r_max or c > self.c_max:
            return 0
        # check down and right
        if (r,c) not in self.memo:
            self.memo[r,c] = self.check_path(r+1,c) + self.check_path(r,c+1)
        return self.memo[r,c]

sol = Solution()
startTime = time.time()
print(sol.uniquePaths(20,20))
endTime = time.time()
print(endTime - startTime)

def uniquePaths(m,n):
    r_max = m-1 
    c_max = n-1 

    @lru_cache
    def unique_paths(r=0, c=0):
        if r == r_max and c == c_max:
            return 1
        if r > r_max or c > c_max:
            return 0
        return ( unique_paths(r+1, c) + unique_paths(r,c+1) )

    return unique_paths()

startTime = time.time()
print(uniquePaths(20,20))
endTime = time.time()
print(endTime - startTime)


def UniquePathsII(grid):
    rows = len(grid)
    cols = len(grid[0])

    r_max = rows-1 
    c_max = cols-1 

    @lru_cache
    def _uniquePathsII(r = 0, c = 0):
        if r == r_max and c == c_max:
            return 1
        if r > r_max or c > c_max or grid[r][c] == 1:
            return 0
        return (_uniquePathsII(r+1, c) + _uniquePathsII(r, c+1))
    return _uniquePathsII()

obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
print(UniquePathsII(obstacleGrid))


def UniquePathsIII(grid):
    rows = len(grid)
    cols = len(grid[0])

    r_max = rows-1 
    c_max = cols-1 

    dirr = [1, -1, 0, 0]
    dirc = [0, 0, 1, -1]
    count = [0]

    def uniquepathsiii(r,c, curr_path, remain ):
        for i in range(4):
            rr = r + dirr[i]
            cc = c + dirc[i]
            if rr < 0 or cc < 0 or rr > r_max or cc > c_max:
                continue
            if (rr,cc) in curr_path or grid[rr][cc] == -1 :
                continue
            if grid[rr][cc] == 2 and remain == 1:
                count[0] += 1
                curr_path = curr_path+[(rr,cc)]
                print(curr_path)
                continue
            uniquepathsiii( rr, cc, curr_path+[(rr,cc)], remain-1 )

    sr = 0 
    sc = 0
    no_obstacles = 0        
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                sr, sc = r,c
            if grid[r][c] >= 0:
                no_obstacles += 1


    uniquepathsiii(sr,sc, [(sr,sc)], no_obstacles-1)
    return count[0]

grid = [[1,0,0,0],[0,0,0,0],[0,0,0,2]]
print(UniquePathsIII(grid))


# def calculateMinimumHP(dungeon):
#     rows = len(dungeon)
#     cols = len(dungeon[0])

#     dir_r = [1, 0]
#     dir_c = [0, 1]

#     result = [float("inf")]
#     def dfs(r,c, current_path, curr_health, min_req_health_so_far):
#         for i in range(2):
#             rr = r + dir_r[i]
#             cc = c + dir_c[i]

#             if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
#                 continue
            
#             if rr == (rows-1) and cc == (cols-1):
#                 current_path = current_path+[(rr,cc)]
#                 print(current_path)
#                 print(min_req_health_so_far)
#                 result[0] = min( result[0], min_req_health_so_far)
#                 continue

#             curr_health += dungeon[rr][cc] 
#             if curr_health<0: 
#                 if abs(curr_health) >= min_req_health_so_far:
#                     min_req_health_so_far = abs(curr_health)+1 
                
            

#             dfs(rr, cc, current_path+[(rr,cc)], curr_health, min_req_health_so_far)
    
#     r = 0 
#     c = 0 
#     current_path = [(r,c)]
#     current_health = dungeon[r][c]
#     min_required_health_so_far = 1
#     if current_health < 0: 
#         min_required_health_so_far = abs(current_health)+1

#     dfs(0, 0, current_path, current_health, min_required_health_so_far )
#     return result[0]

# dungeon = [[-2,-3,3],[-5,-10,1],[10,30,-5]]
# print(calculateMinimumHP(dungeon))


