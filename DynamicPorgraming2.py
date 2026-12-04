from collections import defaultdict, deque
from functools import cache, lru_cache
f

def countBits(n):
    ans = [0 for _ in range(n+1)] 
    ans[1] = 1
    ans[2] = 1
    for i in range(3, n+1):
        ans[i] = ans[i//2] + (i%2)
    
    print(ans)
    return ans[n]


def fib(n):
    dp = [0 for _ in range(n+1) ]
    dp[0] = 1 
    dp[1] = 1 
    
    for i in range(2, n+1):
        dp[i] = dp[i-1]+dp[i-2]

    print(dp)
    return dp[n]

print(fib(30))


def pascalsTriangle(n):
    dp = [[0 for _ in range(n+1)] for _ in range(n+1)]
    if n >= 1:
        dp[1][1] = 1
    for i in range(1,n+1):
        for j in range(1,(n+1)):
            if not dp[i][j]:
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
    print(dp)
    result = [] 
    for i in range(1,n+1):
        temp = []
        k=1
        for j in range(i, 0, -1):
            temp.append(dp[k][j])
            k=k+1
        result.append(temp)

    print(result)

pascalsTriangle(5)

def minCostClimingStairs2(cost):
    cost = [0] + cost
    n = len(cost)
    @cache
    def climb(step):
        if step >= n:
            return 0
        return cost[step] +  min(climb(step+1), climb(step+2))
    return climb(0)

def minCostClimingStairs(cost):
    cost = [0] + cost
    n = len(cost)
    if len(cost) == 1 or len(cost) == 2:
        return 0
    dp = [0 for _ in range(n)]
    dp[0] = cost[0] 
    dp[1] = cost[1]
    dp[2] = cost[2]
    for i in range(3, n):
        dp[i] = cost[i] + min(dp[i-1], dp[i-2])

    return dp[-1]

print(minCostClimingStairs2([10,15,20]))
print(minCostClimingStairs2([1,100,1,1,1,100,1,1,100,1]))

def maxProfit (prices):
    cost = prices[0]
    profit = 0 
    for i in range(len(prices)):
        if prices[i] < cost:
            cost = prices[i]
        profit = max( profit, prices[i]-cost)
    
    return profit

prices = [7,1,5,3,6,4]
print(maxProfit(prices))


def climbStairs(n):
    if n == 1:
        return 1 
    if n == 2:
        return 2
    d = defaultdict(int)
    def climb(step):
        if step == 1:
            return 1 
        if step == 2:
            return 2
        if step in d:
            return d[step]
        d[step] = climb(step-1) + climb(step-2)
        return d[step]

    return climb(n)

print(climbStairs(7))

def isSubsequence(s, t):
    if len(s) > len(t):
        return False
    if len(s) == len(t) and s != t:
        return False
    l = 0
    for i in t:
        if i == s[l]:
            l=l+1
        if l == len(s):
            return True
    
    return False

s = "acb"
t = "ahbgdc"
print(isSubsequence(s, t))


def sortedVowels(n):
    arr = ['a','e','i','o','u']
    result = []

    def combination(j, path, depth):
        if len(path) == depth:
            result.append("".join(path)) 
        else:
            for i in range(j, len(arr)):
                combination( i, path+[arr[i]], depth)
        pass
    
    for i, v in enumerate(arr):
        combination( i, [v], n )

    print(result)

sortedVowels(3)


def countSquares(matrix):
    
    rows = len(matrix)
    cols = len(matrix[0])

    dp = [[0 for _ in range(cols+1)] for _ in range(rows+1)]

    count=0
    for r in range(1, rows+1):
        for c in range(1, cols+1):
            if matrix[r-1][c-1] == 1:
                dp[r][c] = 1+min( dp[r-1][c], dp[r][c-1], dp[r-1][c-1] )
                count += dp[r][c]
    print(dp)

    return count

matrix = \
[
  [0,1,1,1],
  [1,1,1,1],
  [0,1,1,1]
]
print(countSquares(matrix))



def maxSumAfterPartitioning(arr, k):
    
    d = defaultdict(int)
    
    def helper(i, arr):
        if i == len(arr):
            return 0
        if i in d:
            return d[i]
        l = 0 
        max_so_far = float("-inf")
        max_range = min( i+k, len(arr))
        max_sum = float("-inf")
        for j in range( i, max_range ):
            l+=1 
            max_so_far = max(max_so_far, arr[j])
            left_max = l*max_so_far
            right_max = helper(j+1, arr)
            sum = left_max + right_max
            max_sum = max( max_sum, sum )
        print(d)
        d[i] = max_sum 
        return max_sum

    
    return helper(0, arr)


arr = [1,15,7,9,2,5,10]
print(len(arr))

print( maxSumAfterPartitioning(arr, 3) )


def palindromePartition(s):
    res = [] 

    def helper(i, path ):
        if i == len(s):
            res.append(path)
            return        
        for j in range(i, len(s)):
            leftStr = s[i:j+1]
            if leftStr == leftStr[::-1]:
                helper(j+1, path+[leftStr])
                                

    helper(0, [])
    return res

print( palindromePartition("aabb") )



def combination(s):

    res = [] 

    def helper(i, path, d):
        if len(path) == d:
            res.append(path)
        else:
            for j in range(i, len(s)):
                helper(j+1, path+[s[j]], d)

    # for d in range(len(s)+1):
    helper(0, [], 2)

    print(res)

combination("abc")
# My own sum  [1,7,2,5,4,3]
# combination of size 2 such that every element in combination is greater than 3
def combinationII(nums):

    res = []

    def helper( i, path, depth):
        if len(path) == depth:
            res.append(path)
        else:
            for j in range(i, len(nums)):
                print("evaluating  ", nums[j])
                if nums[j] > 3:
                    helper(j+1, path+[nums[j]], depth)

    helper(0,[], 2)
    print(res)

combinationII([1,7,2,5,4,3])


def palindromPartition2(s):
    res = []
    mincut = [len(s)+1] 
    def helper(i, path, d):
        if i == len(s):
            d=d-1
            mincut[0] = min(mincut[0], d)
            # print("curr cut = ", mincut[0], path)
            res.append(path)
        else:
            for j in range(i, len(s)):
                leftStr = s[i:j+1]
                if leftStr == leftStr[::-1]:
                    helper(j+1, path+[leftStr], d+1)

    helper(0, [], 0)
    # print(res)
    print(mincut[0])
    return res

# palindromPartition2("fifgbeajcacehiicccfecbfhhgfiiecdcjjffbghdidbhbdbfbfjccgbbdcjheccfbhafehieabbdfeigbiaggchaeghaijfbjhi")


def palindromePartitionII(s):
    
    @cache
    def helper(i):
        if i == len(s):
            return 0
        min_cost = float("inf")
        for j in range(i, len(s)):
            leftStr = s[i:j+1]
            if leftStr == leftStr[::-1]:
                cost = 1 + helper(j+1)
            min_cost= min(min_cost, cost)
        return min_cost
    
    return helper(0)-1
    
print(palindromePartitionII("aabb"))

# print(palindromePartitionII("fifgbeajcacehiicccfecbfhhgfiiecdcjjffbghdidbhbdbfbfjccgbbdcjheccfbhafehieabbdfeigbiaggchaeghaijfbjhi"))


def generateParenthesis(n):

    res = []
    def canAddOpen(opens_in_combination):
        if opens_in_combination == n:
            return False
        return True
        
    def canAddClose(combination, opens_in_combination, close_in_combination):
        if len(combination) == 0:
            return False
        if close_in_combination >= opens_in_combination:
            return False
        return True

    def helper(combination, opens_in_combination, close_in_combination):
        if len(combination) == 2*n:
            res.append(combination)
        if canAddOpen(opens_in_combination):
            helper(combination+"(", opens_in_combination+1, close_in_combination)
        if canAddClose(combination, opens_in_combination, close_in_combination):
            helper(combination+")", opens_in_combination, close_in_combination+1 )


    helper( "", 0, 0 )

    print(res)

generateParenthesis(1)

import sys
def frogJump(n, heights):

    min_energy = [float("inf")]
    res = []
    def helper(i, path, lostenergy):
        if i == n:
            res.append(path+[i])
            min_energy[0] = min(min_energy[0], lostenergy)
        if i+1 <= n:
            helper(i+1, path+[i], lostenergy + abs(heights[i]-heights[i+1]) )  
        if i+2 <= n:
            helper(i+2, path+[i], lostenergy + abs(heights[i]-heights[i+2]) )

    helper(0, [], 0)
    print(res)
    print(min_energy[0])

frogJump(3, [10,20,30, 10])

def frogJump2(n, heights):

    @cache 
    def helper(i):
        if i <= 0:
            return 0
        left = helper(i-1) + abs(heights[i]-heights[i-1])
        right = helper(i-2) + abs(heights[i]-heights[i-2])
        return min(left, right)
    
    return helper(n-1)

frogJump2(4, [10, 20, 30, 10])


def frogJump3(n, heights, k):

    @cache 
    def helper(i):
        if i <= 0:
            return 0
        mincost = float("inf")
        for j in range(1, k):
            if i-j >= 0:
                cost = helper(i-j) + abs(heights[i]-heights[i-j])
                mincost = min(mincost, cost)
        return mincost
    
    return helper(n-1)

print(frogJump3(4, [10,20,30,10], 2))



def maximumSumOfNonAdjacent(nums):

    summ= [0]

    def helper(i):
        if i == len(nums)-2:
            return max(summ[0] + nums[i], summ[0] + nums[i+1])
        left = 0
        right = 0 
        if i+2<len(nums):
            left = summ[0]+nums[i]+helper(i+2)
        if i+3 < len(nums):
            right = summ[0]+nums[i+1]+helper(i+3)
        return max(left, right)

    return  helper(0)

print( maximumSumOfNonAdjacent([1,5,3,6,9]) ) 

def combinationAnotherWay(nums):

    res = []
    def helper(i, path):
        if i >= len(nums): 
            res.append(path)
            return 
        helper(i+1, path+[nums[i]])
        helper(i+1, path)
    
    helper(0, [])
    print(res)

combinationAnotherWay([1,2,3])


def maximumSumOfNonAdjacent2(nums):
    @cache
    def helper(i):
        if i < 0:
            return 0
        if i == 0:
            return nums[0]
        pick = nums[i] + helper(i-2)
        not_pick = helper(i-1)

        return max(pick, not_pick)

    return helper(len(nums)-1)

print(maximumSumOfNonAdjacent2([1,5,3,6,9]))
print( "--------------------------\n ")


def houseRobber2(nums):
    
    @cache
    def helper(i, end_at):
        if i < end_at:
            return 0
        if i == end_at:
            return nums[i]
        pick = nums[i] + helper(i-2, end_at)
        not_pick = helper(i-1, end_at)
        return max(pick, not_pick)

    # return helper(len(nums)-1, 1 )
    return max( helper(len(nums)-1, 1), helper(len(nums)-2, 0) )
    
print( houseRobber2([2,3,2]) )
    
matrix = [[10, 50,  6],
         [20, 100, 25]]

matrix = [[2,1,3],
          [3,4,6],
          [10,1,6],
          [8,3,7]
         ]
def ninjaTraining2(matrix):
    rows = len(matrix)
    cols = len(matrix[0])


    def f(i, j):
        maxi = float("-inf")
        if i == 0: 
            for k in range(0, cols):
                if k == j:
                    continue
                maxi = max(maxi, matrix[i][k])
            return maxi
        else:
            maxi = float("-inf")
            for k in range(cols):
                if k == j:
                    continue
                maxi = max( maxi, matrix[i][k] + f(i-1, k) )
            return maxi


    return f(rows-1, cols)


def ninjaTraining(matrix):
    
    rows = len(matrix)
    cols = len(matrix[0])
    
    @cache
    def helper(i, j):
        if i == 0:
            if j == 0:
                return max(matrix[i][1], matrix[i][2])
            if j == 1:
                return max(matrix[i][0], matrix[i][2])
            if j == 2:
                return max(matrix[i][0], matrix[i][1])
        first, second, third = 0, 0, 0
        if j != 0:
            first = matrix[i][0] + helper(i-1, 0)
        if j != 1:
            second = matrix[i][1] + helper(i-1, 1)
        if j != 2:
            third = matrix[i][2] + helper(i-1, 2)

        return max(first, second, third) 

            
    return max( helper(rows-1, 0), helper(rows-1, 1), helper(rows-1, 2) )

print( ninjaTraining(matrix) )
print( ninjaTraining2(matrix) )

def uniquePaths2(m,n):

    def f( i, j):
        if i < 0 or j < 0:
            return 0 
        if i == 0 and j == 0: 
            return 1
        left = f( i, j-1 )
        up = f( i-1, j)
        return left + up 

    return f( m-1, n-1 )

print( uniquePaths2(3,4) )


def uniquePathsWithObstacles2(grid):
    rows = len(grid)
    cols = len(grid[0])

    def f( i, j ):
        if i < 0 or j < 0: 
            return 0
        if grid[i][j] == -1:
            return 0
        if i == 0 and j == 0: 
            return 1

        up = f( i-1, j)
        left = f( i, j-1)
        return left + up
        
    return f( rows-1, cols-1 )

def uniquePathsWithObstacle(grid):
    m = len(grid)
    n = len(grid[0])

    dr = [1, 0]
    dc = [0, 1] 

    paths = [0]
    def dfs(r, c):
        if r < 0 or r >= m  or c < 0 or c >= n:
            return 0
        if grid[r][c] == -1:
            return 
        if r == m-1 and c == n-1:
            paths[0] += 1
            return  
        for i in range(2):
            rr = r+dr[i]
            cc = c+dc[i]
            dfs(rr, cc)

    dfs( 0, 0 )
    return paths[0]



def uniquePaths(m, n):
    rows = m
    cols = n
        #down  #right
    dr = [1,     0]
    dc = [0,     1]

    count = [0]
    def dfs(r,c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return 
        if r == rows-1 and c == cols-1:
            count[0] += 1 
        
        for i in range(len(dr)):
            rr = r + dr[i]
            cc = c + dc[i]
            dfs( rr, cc)

    dfs(0, 0)
    return count[0]

print( uniquePaths(3,4) )


def uniquePaths2(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
        #down  #right
    dr = [1,     0]
    dc = [0,     1]

    count = [0]
    def dfs(r,c):

        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if matrix[r][c] == 1:
            print("found obstacle")
            return  
        if r == rows-1 and c == cols-1:
            count[0] += 1 
            return
        for i in range(len(dr)):
            rr = r + dr[i]
            cc = c + dc[i]
            dfs( rr, cc)

    dfs(0, 0)
    return count[0]


matrix = [[0,0,0],
          [0,1,0],
          [0,0,0]]
print( uniquePaths2(matrix) )


grid = [[1,3,1],
        [1,5,1],
        [4,2,1]]

def minimumPathSum2(grid):
    rows = len(grid)
    cols = len(grid[0])

    def f(i,j):
        if i < 0 or j < 0: 
            return float("inf")
        if i == 0 and j == 0:
            return grid[0][0]
        left = grid[i][j] + f(i, j-1)
        up = grid[i][j] + f(i-1, j)
        return min(left, up)

    return f(rows-1, cols-1)


def minimumPathSum(grid):
    rows = len(grid)
    cols = len(grid[0])

    minpathsum = [float("inf")]

    dr = [1, 0]
    dc = [0, 1]

    def dfs(r, c, currpathsum):
        if r < 0 or c < 0 or r >= rows or c >= cols:
            return 0
        currpathsum += grid[r][c]
        if r == rows-1 and c == cols-1:
            minpathsum[0] = min (minpathsum[0], currpathsum)
            return
        
        for i in range(2):
            rr = r + dr[i]
            cc = c + dc[i]
            dfs(rr, cc, currpathsum)

    dfs(0, 0, 0)
    return minpathsum[0]

print( minimumPathSum(grid) )
print("=============================\n")

def minimumPathSum2(grid):
    rows = len(grid)
    cols = len(grid[0])

    mincost = [float("inf")]
    def f(r,c, currsum):
        if r < 0 or c < 0:
            return
        if r == 0 and c == 0:
            mincost[0] = min( mincost[0], currsum + grid[r][c] )
            return
        
        f(r,c-1, currsum + grid[r][c] )
        f(r-1, c, currsum + grid[r][c])
        
    f(rows-1, cols-1, 0)
    print(mincost[0])

minimumPathSum2(grid)


def minimumPathSum3(grid):
    rows = len(grid)
    cols = len(grid[0])
    
    @cache
    def f(r,c):
        if r < 0 or c < 0:
            return float("inf")
        if r == 0 and c == 0:
            return grid[0][0]
        left = grid[r][c] + f(r, c-1)
        up = grid[r][c] + f(r-1, c)
        return min(left, up)
    
    return f(rows-1, cols-1)
    
print( minimumPathSum3(grid) )

def minimumPathSumTriangle(triangle):
    rows = len(triangle)
    res = []
    def f( r,c, currPath ):
        if r >= rows or c > r:
            return float("inf")
        if r == rows-1:
            currPath += [(r,c)]
            res.append(currPath)
            return triangle[r][c]
        down = triangle[r][c] + f(r+1, c, currPath+[(r,c)])
        diagonal = triangle[r][c] + f(r+1, c+1, currPath+[(r,c)])
        return min( down, diagonal)

    
    result = f( 0, 0 , [])
    print(res)
    return result

def minPathSumTriangle(triangle):
    rows = len(triangle)

    minpathsum = [float("inf")]

    dr = [1, 1]
    dc = [0, 1]

    def dfs(r, c, currpathsum):
        if r >= rows or c > r:
            return
        currpathsum += triangle[r][c]
        if r == rows-1: 
            minpathsum[0] = min(minpathsum[0], currpathsum)
            return 
        for i in range(2):
            rr = r+dr[i]
            cc = c+dc[i]
            dfs(rr, cc, currpathsum)
    
    dfs(0,0, 0)
    return minpathsum[0]

print("=============================\n")
triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
print( minPathSumTriangle(triangle) )
print(minimumPathSumTriangle(triangle))

def minPathSumTriangle2(triangle):
    rows = len(triangle)
    if not rows:
        return 0
    
    @cache 
    def f(r,c):
        if r >= rows or c > r:
            return float("inf")
        if r == rows-1:
            return triangle[r][c]
        down = triangle[r][c] + f(r+1, c)
        diagonal = triangle[r][c] + f(r+1, c+1)
        return min(down, diagonal)

    return f(0, 0)

print( minPathSumTriangle2(triangle) )


def MaximumFallingPathSum(grid):
    rows = len(grid)
    cols = len(grid[0])

    @cache
    def f(i,j):
        if i < 0 or j < 0 or j >=cols:
            return float("-inf") 
        if i == 0: 
            return grid[i][j]
        up            = grid[i][j] + f(i-1, j)
        leftdiagonal  = grid[i][j] + f(i-1, j-1)
        rightdiagonal = grid[i][j] + f(i-1, j+1)
        return max( up, leftdiagonal, rightdiagonal)

    maxi = float("-inf")
    for j in range(cols):
        maxi = max(maxi, f(rows-1, j)) 
    
    return maxi

def minPathSumMatrixRow1ToLastRow(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    dr = [1,  1, 1]
    dc = [0, -1, 1]

    minPathSum = [float("inf")]
    res = []
    def dfs(r, c, currPathSum, currPath):
        for i in range(len(dr)):
            rr = r + dr[i]
            cc = c + dc[i]
            if rr < 0 or cc < 0 or rr > rows or cc >= cols:
                continue
            if rr == rows: 
                minPathSum[0] = min(minPathSum[0], currPathSum)
                res.append( (currPath, currPathSum) )
                return
            dfs(rr, cc, currPathSum+matrix[rr][cc], currPath+[matrix[rr][cc]])

    for c in range(cols):  
        dfs(0,c, matrix[0][c], [matrix[0][c]])
    print(res)
    return minPathSum[0]

matrix = [[2,1,3],[6,5,4],[7,8,9]]
print(minPathSumMatrixRow1ToLastRow(matrix))

def minPathSumMatrixRow1ToLastRow2(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    minPathSum = float("inf")

    @cache
    def f(r,c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return float("inf")
        if r == rows-1:
            return matrix[r][c]
        down      =  matrix[r][c] + f(r+1, c)
        leftdiag  =  matrix[r][c] + f(r+1, c-1)
        rightdiag =  matrix[r][c] + f(r+1, c+1)
        return min(down, leftdiag, rightdiag)
    
    for c in range(cols):
        minPathSum = min( minPathSum, f(0, c))
    
    return minPathSum
    
print( minPathSumMatrixRow1ToLastRow2(matrix))


def cherryPick(grid):
    rows = len(grid)
    cols = len(grid[0])

    def f( r, c1, c2):
        if r >= rows or c1 < 0 or c2 < 0 or c1 >= cols or c2 >= cols:
            return float("-inf")
        if r == rows-1:
            if c1 == c2:
                return grid[r][c1]
            else:
                return grid[r][c1] + grid[r][c2]
        cherriesPicked = 0 
        maxi = float("-inf")
        if c1 == c2:
            cherriesPicked = grid[r][c1]
        else:
            cherriesPicked = grid[r][c1] + grid[r][c2]
        for i in range(1, 0, -1):
            for j in range(1, 0, -1):
                val  = cherriesPicked + f( r+1, c1+i, c2+j)
                maxi = max(maxi, val )
        return maxi

    return f(0,0, cols-1)



def minFallingPathSum2(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    minPathSum = float("inf")

    @cache
    def f(r,c):
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return float("inf")
        if r == rows-1:
            return matrix[r][c]
        min_this_row = float("inf")
        for j in range(cols):
            if j == c:
                continue
            min_this_row = min( min_this_row, matrix[r][c] + f(r+1, j))        
        return min_this_row
    
    for c in range(cols):
        minPathSum = min( minPathSum, f(0, c))
    
    return minPathSum

matrix = [[1,2,3],[4,5,6],[7,8,9]]
print( minFallingPathSum2(matrix))


def maxPathSumR(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    @cache
    def f(r, c1, c2):
        if r < 0 or c1 < 0 or r >= rows or c1 >= cols:
            return float("-inf")
        if r < 0 or c2 < 0 or r >= rows or c2 >= cols:
            return float("-inf")
        if r == rows-1:
            if c1 == c2:
                return matrix[r][c1]
            else:
                return matrix[r][c1] + matrix[r][c2]
        maxi = float("-inf")
        for i in [-1,0,1]:
            for j in [-1,0,1]:
                value = 0
                if c1 == c2:
                    value = matrix[r][c1]
                else:
                    value = matrix[r][c1] + matrix[r][c2]                
                value += f(r+1, c1+i, c2+j)
                maxi = max(maxi, value)
            
        return maxi

    return f(0,0,cols-1)

matrix = [[2,3,1,2],
          [3,4,2,2],
          [5,6,3,5]]

print( maxPathSumR(matrix))

# def cherryPickup(grid):
#     rows = len(grid)
#     cols = len(grid[0])

def superSet(arr):

    res = []

    def dfs(i, path):
        if i >= len(arr):
            res.append(path)
            return 
        dfs(i+1, path+[arr[i]])
        dfs(i+1, path)
        
    dfs(0, [])
    print( sorted(res, key=lambda x: len(x)) )

superSet([1,2,3,4])

def subSequenceSumEqualsK(nums, target):

    def f( i, target):
        if i < 0:
            return False
        if target == 0: 
            return True 
        if i == 0: 
            return nums[i] == target
        return ( f( i-1, target-nums[i]) or f( i-1, target) ) 

    return f( len(nums)-1, target )


def subsequenceSumEqualsK(arr, K):
    n = len(arr)
    @cache
    def f(i, k):
        if k == 0: 
            return True
        if i == 0:
            return arr[i] == k
        return f(i-1, k-arr[i]) or f(i-1, k)

    return f(n-1, K)

print( subsequenceSumEqualsK([3,3,3,4,5], 9) )

def canPartition(nums):
    target = sum(nums)
    if target%2:
        return False
    else:
        target = target/2

    def f( i, target ):
        if i < 0: 
            return False 
        if target == 0:
            return True
        if i == 0: 
            return target == nums[i]
        
        return f(i-1, target-nums[i]) or f(i-1, target)
    

    return f( len(nums)-1, target )



def canPartition(nums):
    target = sum(nums)
    if not target or target%2:
        return False
    n = len(nums)

    def f(i, k):
        if k == 0: 
            return True
        if i == 0: 
            return k == nums[i]
        not_take = f(i-1, k)
        take = False
        if nums[i] <= k:
            take = f(i-1, k-nums[i])
        return take or not_take
    return f(n-1, target//2)


print ( canPartition([3,3,3,4,5]) ) 


def partitionSumMinimumDifference(nums):

    minDiff = [float("inf")]
    def f( i, currSum, currPath ):
        if i >= len(nums):
            a = currSum 
            b = totalSum-currSum 
            minDiff[0] = min( minDiff[0], abs(a-b))
            return 
        f( i+1, currSum + nums[i], currPath+[nums[i]])
        f( i+1, currSum, currPath)

    currSum = 0 
    currPath = []
    totalSum = sum(nums)
    f( 0 , currSum, currPath) 
    return minDiff[0]

def partitionArrayForMinimumDifference(nums):

    totalSum = sum(nums)
    minDiff = [float("inf")]
    def f(i,  currPath, currSum, totalSum):
        if i >= len(nums): 
            if len(currPath)!=len(nums):
                a = totalSum - currSum
                b = currSum 
                c = abs(a-b)
                minDiff[0] = min (minDiff[0], c )
            return 
        f(i+1, currPath+[nums[i]], currSum + nums[i], totalSum) 
        f(i+1, currPath, currSum, totalSum)
    
    f(0, [], 0, totalSum)
    return minDiff[0]
nums = [-36, 36]
print(partitionArrayForMinimumDifference(nums))


def subsetSumEqualsKDP(nums):

    summ = sum(nums)
    dp = [[ c == nums[r] for c in range(summ+1)] for r in range(len(nums)) ]
    print(dp)

    for i in range(1, len(nums)):
        for j in range(1,summ+1):
            if dp[i][j] != True:
                dp[i][j] = dp[i-1][j] or dp[i-1][j-nums[i]]
    print(dp)

    i = len(nums)-1 
    minDiff = float("inf")
    for j in range(1,summ+1):
        if dp[i][j]:
            subsetsum = j
            minDiff = min( minDiff, abs( (summ - subsetsum) - subsetsum ) )
    print(minDiff)
subsetSumEqualsKDP([2,3,7])


def countSubSetSumEqualsTarget(nums):
    count = [0]
    def f(i, target):
        if i < 0: 
            return 
        if target == 0:
            count[0]+= 1
        if i == 0:
            if target == nums[0]:
                count[0]+=1 
        f(i-1, target-nums[i])
        f(i-1, target)
        
    f(len(nums)-1)
    return count[0]


nums = [1,2,2,3]
def countSubSequenceEqualsTarget(nums, target): 

    res = []
    count = [0]
    def f( i, currPath, currSum):
        if i >= len(nums):
            if currSum == target:
                res.append(currPath)
                count[0]+= 1
            return
        f( i+1, currPath, currSum)
        f(i+1, currPath+[nums[i]], currSum+nums[i])

    f( 0, [], 0)
    print(res)
    return count[0]

print( countSubSequenceEqualsTarget(nums, 3))
print("=============================================\n")

def countSubSequenceEqualsTarget2(nums, target):

    def f(i, target):
        if target == 0:
            return 1
        if i == 0:
            return target == nums[i]
        not_pick = f(i-1, target)
        pick = 0 
        if nums[i]<=target:
            pick = f(i-1, target-nums[i])
        return not_pick+pick

    return f( len(nums)-1, target)

print( countSubSequenceEqualsTarget2( nums, 4 ) )
print("========================================\n")


def countPartitionsWithGivenDifference(nums, D):

    count = [0]
    totalSum = sum(nums)
    def f( i, currSum, currPath, D):
        if i < 0:
            a = currSum 
            b = totalSum-currSum
            print(currPath)
            if a-b == D:
                count[0]+=1 
            return 
        f( i-1, currSum, currPath, D )
        f( i-1, currSum+nums[i], currPath+[nums[i]], D )

    f( len(nums)-1, 0, [], D)
    return count[0]

print(countPartitionsWithGivenDifference([5,2,6,4], 3))



def countPartitionsGivenDifference(nums, D ):

    def checkDiff( currSum ):
        totalSum = sum(nums)
        remainingSum = totalSum-currSum
        return (currSum - remainingSum) == D

    count = [0]
    def f(i, currSum):
        if i >= len(nums): 
            if checkDiff(currSum):
                count[0]+=1
            return 
        f(i+1, currSum+nums[i])
        f(i+1, currSum)


    f(0, 0)
    return count[0]

nums = [5,2,6,4]
print(countPartitionsGivenDifference(nums, 3))


weights = [3,  2,   4]
values =  [30, 40, 60]
capacity = 6

def knapSackR(weights, values, capacity):

    def f(i, currWeight):
        if i>=len(weights): 
            return 0

        not_pick = f(i+1, currWeight)
        pick = 0 
        if currWeight+weights[i] <= capacity:
            pick = values[i] + f( i+1, currWeight+weights[i])
        return max( pick, not_pick ) 
    
    return f( 0, 0 )


def knapSackRecursion(weights, values, capacity):

    def f( i, currWeight):
        if i >= len(weights):
            return 0
        pick = 0
        if currWeight+weights[i] <= capacity:
            pick = values[i] + f( i+1, currWeight+weights[i])
        not_pick = f( i+1, currWeight)
        return max(pick, not_pick)

    return f(0, 0)
    


print( knapSackRecursion(weights, values, capacity) )


def coinChange(coins, amount):

    def f( i, amount ):
        if i < 0: 
            return float("inf")
        if i == 0:
            if amount % coins[0] == 0:
                return amount/coins[0]
            else:
                return float("inf")
        not_take = f( i-1, amount)
        take = float("inf")
        if coins[i] <= amount: 
            take = 1+f(i, amount-coins[i])
        return min( take, not_take )
     
    return f( len(coins)-1, amount )



def coinChange2(coins, amount): 

    res = []
    minCoins = [float("inf")] 
    def f( i, currAmount, currCoins):
        if i >= len(coins) or currAmount > amount: 
            return 
        if currAmount == amount:
            res.append(currCoins)
            minCoins[0] = min( minCoins[0], len(currCoins) )
            return 
        f(i, currAmount+coins[i], currCoins+[coins[i]])
        f(i+1, currAmount, currCoins)

    f(0, 0, [])
    print(res)
    return (minCoins[0])

print( coinChange2([1,5,6,8], 11) )


def coinChange(coins, amount):

    res = []
    def f( i, currSum, currPath ):
        if i >= len(coins) or currSum > amount: 
            return
        if currSum == amount: 
            res.append(currPath)
            return
        f(i, currSum+coins[i], currPath+[coins[i]])
        f(i+1, currSum, currPath)

    f(0, 0, [])
    print(res)
    return min(res, key= lambda x:len(x))

print( coinChange([1,5,6,8], 11) )

coins = [1,5,6,8]
amount = 11
def coinChangeDP(coins, amount):

    dp = [[0 for _ in range(amount+1)] for _ in range(len(coins)+1) ]

    for c in range(amount+1):
        dp[0][c] = float("inf")
    for r in range(len(coins)+1):
        dp[r][0] = 0 

    for r in range(1, len(coins)+1 ):
        for c in range(1, amount+1):
            if c >= coins[r-1]:
                dp[r][c] = min( dp[r-1][c], 1+dp[r][c-coins[r-1]] )
            else:
                dp[r][c] = dp[r-1][c]
    print(dp)
    return dp[-1][-1]

print( coinChangeDP(coins, amount))

nums = [1,2,3,1]
target = 3 

def targetSumEqualsK2(nums, target):
    count = [0]
    res = []
    def f( i, currTarget, currPath): 
        if currTarget == target and len(currPath) == len(nums):
            res.append(currPath)
            count[0]+=1 
            return 1

        if i >= len(nums):
            return 0

        add = f(i+1, currTarget+nums[i], currPath+[nums[i]])
        sub = f(i+1, currTarget-nums[i], currPath+[-1*nums[i]])        
        return add+sub

    result = f(0, 0,[])
    print(res)
    return result

print( targetSumEqualsK2(nums, target) )


def targetSumEqualsK(nums, target):
    count = [0]
    res = []
    def f(i, currSum, currPath):
        if currSum == target and len(currPath)==len(nums):
            count[0] += 1
            res.append(currPath)
            return 1
        if i >= len(nums):
            return 0
        add = f( i+1, currSum+nums[i], currPath+[1])
        subtract = f( i+1, currSum-nums[i], currPath+[-1])
        return add+subtract

    result = f(0, 0, [])
    print(res)
    return result

nums = [1,1,1,1,1,1,1]
target = 1

# nums = [1]
# target = 1

print( targetSumEqualsK( nums, target))



def coinChanges2(coins, target):

    res = []
    count = [0]
    def f(i, currSum, currPath):
        if i >= len(coins):
            return
        if currSum > target:
            return 
        if currSum == target: 
            res.append(currPath)
            count[0] += 1 
            return 
        f( i, currSum+coins[i], currPath+[coins[i]])
        f( i+1, currSum, currPath)
    
    f( 0, 0, [])
    print(res)
    print(count[0])

coins = [1,2,3]
target = 4 
coinChanges2(coins, target)


def coinChange2(coins, amount):
    count = [0]
    res = []
    def f(i, currSum, currPath):
        if i >= len(coins):
            return
        if currSum > amount:
            return 
        if currSum == amount:
            res.append(currPath)
            count[0]+=1 
            return
        f( i, currSum+coins[i], currPath+[coins[i]] )
        f( i+1, currSum, currPath )

    f(0, 0, [])
    print(res)
    return count[0]

coins = [1,2,5]
amount = 5
print( coinChange2(coins, amount) )


def coinChange2OtherWay(coins, amount):

    def f(i, target):
        if i == 0:
            return (target % coins[0] == 0)
        not_take = f(i-1, target)
        take = 0 
        if target >= coins[i]:
            take = f(i, target-coins[i])
        return not_take + take

    return f( len(coins)-1, amount)

coins = [1,2,5]
amount = 5
print( coinChange2OtherWay(coins, amount) )


def UnBoundedKnapSack(weights, values, capacity):
    res = []
    
    def f( i, currWeight):
        if i == 0:
            return values[0]*(currWeight//weights[0])
        not_pick = f(i-1, currWeight)
        pick = float("-inf")
        if weights[i] < currWeight:
            pick = values[i] + f(i, currWeight-weights[i])
        return max(pick, not_pick)
    
    return f(len(weights)-1, capacity)

weights = [2,4,6]
capacity = 10 
values = [5,11,13]
print( UnBoundedKnapSack( weights, values, capacity ) )

def unBoundedKnapSack(weights, values, capacity):

    res = []

    def f(i, currWeight, currValue, currPath):
        if i >= len(weights):
            return 
        if currWeight > capacity:
            return 
        if currWeight == capacity: 
            res.append( (currPath, currValue) )
            return 
        # take
        f( i, currWeight+weights[i], currValue+values[i], currPath+[weights[i]])
        # not take
        f( i+1, currWeight, currValue, currPath)

    f(0, 0, 0, [])
    print(res)

weights = [2,4,6]
capacity = 10 
values = [5,11,13]
unBoundedKnapSack( weights, values, capacity )

prices = [2,5,7,8,10]
def rodCut(prices, N):

    def f(i, l):
        if l == 0: 
            return 0
        if i == 0: 
            return prices[i] * l
        not_pick = f(i+1, l)
        pick = float("-inf")
        if i+1 < l:
            pick = prices[i] + f(i, l-(i+1))
        return max(pick, not_pick)    

    return f(len(prices)-1, N)



prices = [2,5,7,8,10]
def rodCutting(prices):

    piece = [1,2,3,4,5]
    maxi = [float("-inf")]
    allPaths = []
    def f( i, currPieceLength, currValue, currPath):
        if i >= len(prices):
            return 
        if currPieceLength > len(prices):
            return 
        if currPieceLength == len(prices):
            allPaths.append( (currPath, currValue) )
            maxi[0]= max(maxi[0], currValue)
            return 
        f(i, currPieceLength+piece[i], currValue+prices[i], currPath+[piece[i]])
        f( i+1, currPieceLength, currValue, currPath)
        
    f(0, 0, 0, [])
    print(allPaths)
    return maxi[0]
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")
print( rodCutting(prices))


 



def LCS(str1, str2): 
    res = []
    def f(i,j, currPath):    
        if i < 0 or j < 0:
            res.append(currPath)
            return 0
        if str1[i] == str2[j]:
            return 1+f(i-1, j-1, currPath+[str1[i]] )
        else:
            return max ( f(i-1,j, currPath), f(i,j-1, currPath) )

    result = f(len(str1)-1, len(str2)-1, [])
    print(res)
    return result

print( LCS("acdb", "cedb") )


def longestCommonSubString(str1, str2):

    def f( i, j ): 
        if i < 0 or j < 0:
            return 0 
        if str1[i] == str2[j]:
            return 1+f(i-1, j-1)
        else:
            f(i-1, j)
            f(i, j-1)
            return 0
        
    return f( len(str1)-1, len(str2)-1 )


def longestCommonSubSequence(str1, str2):

    def f( idx1, idx2):
        if idx1 < 0 or idx2 < 0:
            return 0

        if str1[idx1] == str2[idx2]:
            return 1 + f( idx1-1, idx2-1 )
        else:
            return max( f(idx1-1, idx2), f( idx1, idx2-1))

    return f( len(str1)-1, len(str2)-1 )

print( longestCommonSubSequence("acdb", "cedb") ) 


def printlongestCommonSubSequence(str1, str2):

    lcs = [""]
    def f( idx1, idx2, currPath):
        if idx1 < 0 or idx2 < 0:
            return ""
                    
        if str1[idx1] == str2[idx2]:
            print("adding ", str1[idx1], " ", currPath)
            return str1[idx1]+ f( idx1-1, idx2-1, currPath+[str1[idx1]] )
        else:
            leftStr = ""
            rightStr = ""
            leftStr = f(idx1-1, idx2, currPath)
            rightStr = f( idx1, idx2-1, currPath)
            return leftStr if len(leftStr) > len(rightStr) else rightStr

    return f( len(str1)-1, len(str2)-1, [] )
    # return "".join(reversed(lcs[0]))

print( printlongestCommonSubSequence("abcde", "bdgek") ) 


def longestCommonSubString(str1, str2):

    def f( idx1, idx2):
        if idx1 < 0 or idx2 < 0:
            return 0

        if str1[idx1] == str2[idx2]:
            return 1 + f( idx1-1, idx2-1 )
        else:
            f(idx1-1, idx2)
            f( idx1, idx2-1)
            return 0

    return f( len(str1)-1, len(str2)-1 )

print( longestCommonSubString("acdbgkhhhhh", "cedbgkhhhhh") ) 


def longPalindromicSubsequence(str1):
    reversed_str = str1[::-1]
    
    @cache 
    def f( i, j): 
        if i < 0 or j < 0: 
            return 0 
        if str1[i] == reversed_str[j]: 
            return 1+f(i-1, j-1)
        else:
            return max( f(i-1, j), f(i,j-1) )

    return f( len(str1)-1, len(reversed_str)-1 )



def longestCommonPalindromicSubSequence(str1):

    reversed_str = str1[::-1]
    print(reversed_str)
    l = len(str1)+1

    dp = [[0 for _ in range(l) ] for _ in range(l) ]

    for r in range(1,l):
        for c in range(1, l):
            if str1[r-1] == reversed_str[c-1]:
                dp[r][c] = 1+dp[r-1][c-1]
            else:
                dp[r][c] = max( dp[r-1][c], dp[r][c-1])
    print(dp)
    return dp[-1][-1]


print( longestCommonPalindromicSubSequence("agbdba") )

def longestCommonPalindromicSubsequence2(str1):
    reversed_str = str1[::-1]

    def f(idx1, idx2):

        if idx1 < 0 or idx2 < 0: 
            return 0

        if str1[idx1] == reversed_str[idx2]:
            return 1 + f(idx1-1, idx2-1)
        else:
            return max( f(idx1, idx2-1), f(idx1-1, idx2) )


    return f(len(str1)-1, len(reversed_str)-1 )


print(longestCommonPalindromicSubsequence2("agbdba"))



# def fourthBit(number):
#     for _ in range(3):
#         number = number >> 0b1
#         print(number) 
#     return (number & 1)

# print( fourthBit(77))


str1 = "brute"
str2 = "groot"

def shortestCommonSuperSequence(str1, str2):
    def f(idx1, idx2):
        if idx1 >= len(str1) or idx2 >= len(str2):
            return ""
        if str1[idx1] == str2[idx2]:
            return str1[idx1] + f( idx1+1, idx2+1)
        else:
            leftStr = ""
            rightStr = ""
            leftStr = str1[idx1] + f( idx1+1, idx2)
            rightStr = str2[idx2] + f( idx1, idx2+1)
            return leftStr if len(leftStr) < len(rightStr) else rightStr

    return f(0, 0)
    

print( shortestCommonSuperSequence(str1, str2) )
 

def distinctSubSequence(str1, str2):

    def f( i, j ):
        if j < 0: 
            return 1 
        if i < 0:
            return 0 

        if str1[i] == str2[j]: 
            pick = f(i-1, j-1)
            not_pick = f( i-1, j)
            return pick + not_pick
        else:
            return f(i-1, j)

    return f( len(str1)-1, len(str2)-1 )

print(distinctSubSequence("babgbag", "bag"))

def distinctSubsequence(str1, str2):

    count = [0]
    res = []
    def f(idx1, currPath):
        if idx1 >= len(str1):
            if len(currPath) == len(str2):
                if currPath == str2:
                    count[0] += 1
            res.append(currPath)
            return
        f(idx1+1, currPath+str1[idx1])
        f(idx1+1, currPath)

    f(0, "")
    print(sorted(res, key=lambda x: len(x)))
    print(count[0])


distinctSubsequence( "babgbag", "bag")

def distinctSubsequence2(str1, str2):
    def f(i, j):
        if j < 0: 
            return 1
        if i < 0:
            return 0

        if str1[i] == str2[j]:
            return f(i-1, j-1) + f(i-1, j)
        else:
            return f(i-1, j) 

    return f(len(str1)-1, len(str2)-1)

print( distinctSubsequence2( "babgbag", "bag") ) 


def editDistance(s1, s2):

    def f( i,j ): 
        if i < 0: 
            return j+1
        if j < 0: 
            return i+1
        
        if s1[i] == s2[j]: 
            return f(i-1, j-1)
        else: 
            add = 1 + f(i, j-1)
            delete = 1 + f(i-1, j)
            replace = 1+ f(i-1, j-1)
            return min(add, delete, replace)

    
    return f( len(s1)-1, len(s2)-1 )


def editDistance(s1, s2):

    if len(s1) < len(s2):
        s1, s2 = s2, s1 
    dp = {}

    def f(i, j):
        # base case
        if j < 0:
            return i+1 
        if i < 0:
            return j+1 

        if (i,j) in dp: 
            return dp[(i,j)]

        if s1[i] == s2[j]:
            dp[(i,j)] = f(i-1,j-1)
        else:
            insert = 1+f(i,j-1)
            delete = 1+f(i-1, j)
            replace = 1+f(i-1, j-1)
            dp[(i,j)] = min( insert, delete, replace) 
        return dp[(i,j)] 

    return f( len(s1)-1, len(s2)-1 )

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print( editDistance("horse", "ros") )





s1 = "?ay"
s2 = "ray"
def wildCharMatching(s1, s2):
    def f(i, j):
        # base case 
        if i < 0 and j < 0:
            return True
        if i < 0 and j >= 0: 
            return False
        if i >= 0 and j < 0:
            for k in range(i+1):
                if s1[k] != "*":
                    return False
            return True
        if s1[i] == s2[j] or s1[i] == "?":
            return f(i-1, j-1)
        elif s1[i] == "*":
            return f(i, j-1) or f(i-1, j)
        return False

    return f(len(s1)-1, len(s2)-1)

print( wildCharMatching("abf*cd","abdefcd") )


prices = [7,1,5,3,6,4]
def bestTimetoBuyAndSellStocks(prices):

    profit = 0 
    cost = prices[0]
    for price in prices: 
        cost = min( cost, price )
        profit = max( profit, price - cost)

    return profit
    
print( bestTimetoBuyAndSellStocks(prices) )

def bestTimeToBuyAndSellStocks2(prices):
    bought_price = prices[0]
    total_profit = 0  
    for price in prices:
        curr_profit = max( 0, price - bought_price)
        total_profit += curr_profit
        bought_price = price
    return total_profit

print( bestTimeToBuyAndSellStocks2(prices))


def BestTimetoBuyAndSellII(prices): 

    def f( i, allowed_to_buy): 
        if i == len(prices): 
            return 0 

        if allowed_to_buy: 
            profit = max( -prices[i]+f(i+1, False), f(i+1, True) ) 
        else: 
            profit = max( prices[i]+f(i+1, True), f(i+1, False) )
        return profit 

    return f( 0, True)

print( BestTimetoBuyAndSellII(prices) )


def bestTimeToBuyAndSellStocks2Recursive(prices):
    
    def f(i, allowed_to_buy):
        if i >= len(prices):
            return 0

        if allowed_to_buy:
            buy = -prices[i] + f(i+1, False)
            not_buy  = 0 + f(i+1, True)
            return max(buy, not_buy)
        else: 
            sell = prices[i] + f( i+1, True)
            not_sell = 0 + f(i+1, False)
            return max(sell, not_sell)

    return f( 0, True)

print( bestTimeToBuyAndSellStocks2Recursive(prices))


def BestTimeToBuyAndSellIII(prices, K): 


    def f( i, allowed_to_buy, k ):
        if k == 0: 
            return 0
        if i >= len(prices):
            return 0
        
        if allowed_to_buy: 
            profit = max( -prices[i]+f(i+1, False, k), f(i+1, True, k) )
        else: 
            profit = max( prices[i]+f(i+1, True, k-1), f(i+1, False, k) )
        return profit

    f( 0, True, K)


def bestTimeToBuyAndSellStocks3Recursive(prices, K):
    
    def f(i, allowed_to_buy, transactions_left):
        if i >= len(prices) or transactions_left == 0:
            return 0

        if allowed_to_buy:
            buy = -prices[i] + f(i+1, False, transactions_left)
            not_buy  = 0 + f(i+1, True, transactions_left)
            return max(buy, not_buy)
        else: 
            sell = prices[i] + f(i+1, True, transactions_left-1)
            not_sell = 0 + f(i+1, False, transactions_left)
            return max(sell, not_sell)

    return f( 0, True, K)

prices = [3,3,5,0,0,3,1,4]
print( bestTimeToBuyAndSellStocks3Recursive(prices, 1))


def bestTimeToBuyAndSellWithCoolDown(prices, coolDownPeriod): 

    def f(i, allowed_to_buy):
        #Base cases 
        if i >= len(prices): 
            return 0 
        if allowed_to_buy: 
            buy = -prices[i] + f( i+1, False)
            not_buy = f(i+1, True)
            return max( buy, not_buy)
        else: 
            sell = prices[i] + f(i+1+coolDownPeriod, True)
            not_sell= f(i+1, False)
            return max(sell, not_sell) 

    return f(0, True) 

bestTimeToBuyAndSellWithCoolDown(prices)

def bestTimeToBuyAndSellStocks4Recursive2(prices, coolDownPeriod):

    def f(i, allowed_to_buy):
        if i >= len(prices):
            return 0
        
        if allowed_to_buy:
            buy = -prices[i] + f(i+1, False)
            not_buy = 0 + f(i+1, True)
            return max( buy, not_buy )
        else: 
            sell = prices[i] + f(i+1+coolDownPeriod, True)
            not_sell = 0 + f(i+1, False)
            return max(sell, not_sell)

    return f(0, True)

prices = [4,9,0,4,10]
coolDownPeriod = 1
print( bestTimeToBuyAndSellStocks4Recursive2(prices, coolDownPeriod) )


def bestTimeToBuyAndSellStockWithTransactionFeeRecursive(prices, fees):

    def f(i, allowed_to_buy):
        # base case 
        if i >= len(prices):
            return 0 
        
        if allowed_to_buy: 
            buy = -prices[i] + f(i+1, False)
            not_buy = 0 + f(i+1, True)
            return max(buy, not_buy)
        else: 
            sell = prices[i]-fees + f(i+1, True)
            not_sell = 0 + f(i+1, False)
            return max(sell, not_sell)
        
    return f(0, True)

prices = [1,3,2,8,4,9]
fees = 2 
print( bestTimeToBuyAndSellStockWithTransactionFeeRecursive(prices, fees) )

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

def LenOfLIS(nums): 

    def f( i, currMax):
        if i >= len(nums): 
            return 0 
        else:
            if nums[i] > currMax:
                take = 1+ f(i+1, nums[i])
                not_take = f(i+1, currMax)
                return max(take, not_take)
            else: 
                return f(i+1, currMax)
    

    return f( 0, float("-inf"))

def lenOfLongestIncreasingSubsequence(nums): 

    def f(i, currMax, prevIdx):
        if i >= len(nums):
            return 0
        not_take = f( i+1, currMax, prevIdx)
        
        if i == -1 or nums[i] > currMax: 
            take = 1+ f( i+1, nums[i], i)
        return max(take, not_take)
        
    return f(0, float("-inf"), -1)

nums = [10, 9, 2,5,3,7,101,18, 8, 9]
print(lenOfLongestIncreasingSubsequence(nums))


def largestDivisibleSubset(nums): 
    nums = sorted(nums)
    def f(i, prevDivisor): 
        if i >= len(nums): 
            return 0 
        if nums[i]%prevDivisor == 0: 
            take = 1+ f(i+1, nums[i])
            not_take = f(i+1, prevDivisor)
            return max(take, not_take)
        else: 
            return f(i+1, prevDivisor)

    f(0, 1)



def longestStringChain(words):

    words = sorted(words, key=lambda x:len(x))
    print(words)
    def compare(word1, word2):
        print("comparing ", word1, " & ", word2)
        if abs(len(word1) - len(word2)) != 1:
            print("returning False")
            return False
        if len(word1) > len(word2):
            longer, shorter = word1, word2
        else:
            longer, shorter = word2, word1 
        for i in range(len(longer)):
            newword = longer[:i] + longer[i+1:]
            if newword == shorter:
                print("returning True")
                return True
        print("returning False")
        return False

    def f(i, prevWord):
        if i >= len(words):
            return 0
        if not prevWord or compare(words[i], prevWord):
            take = 1 + f(i+1, words[i])
            not_take = f(i+1, prevWord)
            return(max(take, not_take))
        else:
            return f(i+1, prevWord)
        
    
    return f(0, None)

words = ["a","b","ba","bca","bda","bdca"]
words = ["xbc","pcxbcf","xb","cxbc","pcxbc"]

print( longestStringChain(words))

# num = 
# def longestBitonicSequence(nums):

cuts= [1,3,4,5]
stick = 7
def minimumCostTocutStick(cuts, stick):

    cuts = [0] + cuts + [stick]
    print(cuts)
    @cache
    def f(i, j):
        if i > j:
            return 0
        minCost = float("inf")
        for k in range(i, j+1):
            left = f(i, k-1)
            right = f(k+1, j)
            cost = (cuts[j+1] - cuts[i-1]) + left + right
            minCost = min(minCost, cost)
        return minCost
    
    return f(1, len(cuts)-2)

print(minimumCostTocutStick(cuts, stick))


nums= [3,1,5,8]
def burstBalloons(nums):
    nums = [1] + nums + [1]
    @cache
    def f(i, j):
        if i > j: 
            return 0
        maxCoins = 0 
        for k in range(i,j+1):
            left = f(i,k-1)
            right = f(k+1, j)
            coins = ( nums[i-1] * nums[k] * nums[j+1] ) + left + right
            maxCoins = max( maxCoins, coins)
        return maxCoins

    return f(1, len(nums)-2 )

print( burstBalloons(nums) )


# def expressionEvaluationToTrue(str):

#     def f(i, j, isTrue):
#         if i > j:
#             return 0 
#         if i == j:
#             if isTrue:
#                 return 1 if str[i] == "T" else 0
#             else:
#                 return 1 if str[i] == "F" else 0
#         ways = 0
#         for k in range(i+1,j, 2):
#             leftTrue = f(i, k-1, True)
#             leftFalse = f(i, k-1, False)
#             rightTrue = f(k+1, j, True)
#             rightFalse = f(k+1, j, False)

#             if str[k] == "&":



#     f( 0, len(str)-1 )


def partitionArrayMaxSum(nums,partitionLength):

    @cache
    def f(i):
        if i >= len(nums):
            return 0 
        maxSum = 0 
        l=0
        maxi = float("-inf")
        for j in range(i, min(len(nums), i+partitionLength) ):
            l+=1
            # print(nums[j:j+l])
            maxi = max(maxi, nums[j])
            leftSum = l*maxi
            # print(leftSum)
            rightSum = f(j+1)
            # print(rightSum)
            currSum = leftSum + rightSum
            maxSum = max(maxSum, currSum)
        return maxSum 

    return f(0)

print( partitionArrayMaxSum([1,2,3,4],3) )

cards = [('H',3), ('H', 4), ("S", 4), ('D', 5), ('D', 1), ('D', 4), ('D', 7)] 


def maxPokerCardPick(cards):

    def match(pair1, pair2) -> bool:
        return (pair1[0] == pair2[0]) or (pair1[1] == pair2[1])

    res = []
    def f(i, prevCard, currPath):
        if i >= len(cards):
            res.append(currPath)
            return 0
        if prevCard == None or match(prevCard, cards[i]):
            pick = 1+f( i+1, cards[i], currPath+[cards[i]])
            not_pick = f( i+1, prevCard, currPath)
            return max(pick, not_pick)
        else:
            return f(i+1, prevCard, currPath)
        
    value = f( 0, None, [] )
    print(res)
    return value
print( maxPokerCardPick(cards) )


cards2 = [("H",3), ("H",4), ("S",4)]
def maxPokerCardPick2AllCombination(cards):
    res = []
    def f(i, prevCard, currPath):
        if i >= len(cards):
            res.append(currPath)
            return 0
        f( i+1, cards[i], currPath+[cards[i]])
        f( i+1, prevCard, currPath)
        
    value = f( 0, None, [] )
    print(res)
    return value
print( maxPokerCardPick2AllCombination(cards2) )

cards2 = [("H",3), ("H",4), ("S",4)]

def maxPokerCardPick2AllPermutation(cards):
    
    def match(pair1, pair2):
        return pair1[0] == pair2[0] or pair1[1] == pair2[1]

    def permutation(cards):
        if len(cards) == 0: 
            return []
        if len(cards) == 1:
            return [cards[0]]
        result = []
        for i in range(len(cards)):
            curr = cards[i]
            remList = cards[:i] + cards[i+1:]
            for p in permutation(remList):
                if match(curr, p):   
                    result.append(curr+ p)

        return result

    for p in permutation(cards):
        print( p )

cards2 =  [('H',3), ('H', 4), ("S", 4), ('D', 5), ('D', 1), ('D', 6), ('D', 7)] 
print( maxPokerCardPick2AllPermutation(cards2) )


def getMaxPokerCards(cards):

    d = defaultdict(list)

    def match(pair1, pair2):
        return pair1[0] == pair2[0] or pair1[1] == pair2[1]

    for i in range(len(cards)):
        for j in range(len(cards)):
            if j == i:
                continue
            elif match(cards[i], cards[j]):
                d[i].append(j)

    print(d)

    visited = set()
    def explore_neighbors(node, currPath):
        if node in visited:
            return
        visited.add(node) 
        currPath.append(node)
        for neighbor in d[node]: 
            explore_neighbors(neighbor, currPath)

    for i in d:
        if i not in visited:
            currPath = []
            explore_neighbors(i, currPath)
            print(currPath)


cards2 =  [('H',3), ('H', 4), ("S", 4), ('D', 5), ('D', 1), ('D', 4), ('D', 7)] 
print( getMaxPokerCards(cards2) )



def climbSteps(n):
    dp = [0]*(n+1)
    if n == 1:
        dp[1] = 1
    if n == 2:
        dp[2] = 2
    for i in range(3,n+1):
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp[n]


