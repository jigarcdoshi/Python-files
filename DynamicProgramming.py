from collections import deque
from collections import defaultdict
from functools import lru_cache


class Solution(object):
    def climbStairs(self, n):
        nums = [-1]*(n+1)
        nums[0] = 1
        nums[1] = 1  
        def helper(j):
            if nums[j] != -1:
                return nums[j]  
            nums[j] = helper(j-1) + helper(j-2)
            return nums[j]
        return helper(n)
        
    def climbStairs2(self, n):
        nums = [-1]*(n+1)
        nums[0] = 1
        nums[1] = 1
        for i in range(2, n+1):
            nums[i] = nums[i-1]+ nums[i-2]
        return nums[n]

    def lengthOfLIS(self, nums): #Longest Increasing Subsequence
        l = len(nums)
        if not l:
            return 0 
        if l == 1:
            return 1 
        T = [1]*l
        for i in range(1,l):
            for j in range(0,i):
                if nums[j] < nums[i]:
                    T[i] = max(T[i], T[j]+1)
        
        # print(T)
        maxlen = 0
        for i in range(l):
            maxlen = max(maxlen, T[i])
        return maxlen

    def lenOfLIS(self, nums):
        l = len(nums)
        def LISHelper(nums, prevVal, currIdx, l):
            if currIdx == l:
                return 0
            taken = 0 
            nottaken = 0 
            if nums[currIdx] > prevVal:
                taken = 1+LISHelper(nums, nums[currIdx], currIdx+1, l)
            nottaken = LISHelper(nums, prevVal, currIdx+1, l)
            return max(taken, nottaken)    

        return(LISHelper(nums, float("-inf"), 0, l))

    def minCostClimbingStairsDP(self, cost):
        l = len(cost)
        totalcost = [-1]*(l+1)
        def helper(i,l):
            if i >= l:
                return 0
            if totalcost[i] != -1:
                return totalcost[i]
            else:
                a = cost[i]+min(helper(i+1, l), helper(i+2, l))
                totalcost[i] = a
                return a

        a =  min(helper(0,l), helper(1,l))
        print(a)
        print(totalcost)
        return a

    def minCostClimbingStairs(self, cost):
        l = len(cost)
        def helper(i,l):
            if i >= l:
                return 0
            return cost[i]+min(helper(i+1, l), helper(i+2, l))
                
        a =  min(helper(0,l), helper(1,l))
        print(a)
        return a

    def deckRevealedIncreasing(self, deck):
        deck.sort()
        res = deque()
        while deck:
            if res:
                res.appendleft(res.pop())
            res.appendleft(deck.pop())
        return list(res)

    def pancakeSort(self, nums):
        output = [] 
        b = sorted(nums)
        if nums == b:
            return output 
        newnums = nums
        while b and newnums != b:
            temp = b.pop()
            pos = newnums.index(temp)
            if pos:
                output.append(pos+1)
                temp1 = newnums[:pos+1]
                temp1.reverse()
                newnums = temp1 + newnums[pos+1:]
            output.append(len(newnums))
            newnums = newnums[::-1]
            newnums.pop()
        return output

    def kidsWithCandies(self, candies, extraCandies):
        temp = max(candies)
        return [j+extraCandies >=temp for j in candies ]


    def majorityElement(self, nums):
        d = defaultdict(int)
        l = len(nums)
        target = l/3
        output = set()
        for i in nums:
            d[i]+=1 
            if d[i] >= target:
                output.add(i)
        return output

    def majorityElement(self, nums): # Boyers Moores Voting Algorithm 
        v1 = [None, 0]
        v2 = [None, 0]
        for i in nums:
            if i == v1[0]:
                v1[1]+=1
            elif i == v2[0]:
                v2[1]+=1
            elif v1[1] == 0:
                v1 = [i, 1]
            elif v2[1] == 0:
                v2 = [i, 1]
            else:
                v1[1] = v1[1]-1
                v2[1] = v2[1]-1
        result = [ x for x in [v1[0], v2[0]] if nums.count(x) > len(nums)//3 ]
        return result

    def findTheDistanceValue(self, arr1, arr2, d):
        
        def getclosest(left, right, target):
            if target-left >= right-target:
                return right
            else:
                return left

        def findClosestElementInArray(arr, target):
            left = 0 
            right = len(arr)
            if target <= arr[left]:
                return arr[left]
            if target >= arr[right-1]:
                return arr[right-1]

            while left < right:
                mid = (left+right)//2
                if target == arr[mid]:
                    return arr[mid]
                if target < arr[mid]:
                    if mid > 0 and target > arr[mid-1]:
                        return getclosest(arr[mid-1], arr[mid], target)
                    right = mid
                else:
                    if mid < right - 1 and target < arr[mid+1]:
                         return getclosest(arr[mid], arr[mid+1], target)
                    left = mid+1

            return arr[mid]    

        count = 0
        arr2.sort()
        for i in arr1:
            print(i)
            ele = findClosestElementInArray(arr2, i)
            print(ele)
            if abs(i-ele) > d:
                count+=1 

        return count


    def isPossibleDivide(self, nums, k):
        if len(nums)%k:
            return False
        output = []
        d = defaultdict(int)
        nums.sort()
        for i in nums:
            d[i]+=1
        for i,v in d.items():
            if d[i]:
                temp = []
                for n in range(i, i+k):
                    if n not in d or not d[n] or d[n]<v:
                        return False
                    temp.append(n)
                    d[n]-=v
                output.append(temp)
        print(output)
        return True

    def minDays(self, bloomDay, m, k):
        if len(bloomDay)<m*k:
            return -1
        mindays = min(bloomDay)
        maxdays = max(bloomDay)
        tempbloomDay = sorted(bloomDay)
        for day in tempbloomDay:
            count = 0
            for i,j in enumerate(bloomDay):
                if j == day:
                    bloomDay[i] = -1
            i=0
            while i <= len(bloomDay)-k:
                if sum(bloomDay[i:i+k]) == -k:
                    count+=1
                    i+=k
                    if count == m:
                        return day
                else:
                    i+=1
            
        return -1
            
    def matrixBlockSum(self, mat, k):
        rows = len(mat)
        cols = len(mat[0])
        dp = [[0 for c in range(cols)] for r in range(rows)]
        A =  [[0 for c in range(cols)] for r in range(rows)]
        B =  [[0 for c in range(cols)] for r in range(rows)]
        dp[0][0] = mat[0][0]
        for r in range(1,rows):
            dp[r][0] = mat[r][0]+dp[r-1][0]
        for c in range(1,cols):
            dp[0][c] = mat[0][c]+dp[0][c-1]
            
        for r in range(1,rows):
            for c in range(1,cols):
                dp[r][c] = mat[r][c] + dp[r-1][c] + dp[r][c-1] - dp[r-1][c-1]
        
        # print(dp)

        for r in range(rows):
            for c in range(cols):
                if r - k < 0:
                    top = 0
                else:
                    top = r-k
                if r+k >= rows:
                    bottom = rows-1
                else:
                    bottom = r+k
                if c-k < 0:
                    left = 0
                else:
                    left = c-k 
                if c+k >= cols:
                    right = cols-1
                else:
                    right=c+k
                A[r][c] = [top, left, bottom, right]
        # print(A)

        def helper(r1, c1, r2, c2, dp):
            res = dp[r2][c2]
            if c1 > 0:
                res -= dp[r2][c1-1]
            if r1 > 0:
                res -= dp[r1-1][c2]
            if r1>0 and c1>0:
                res += dp[r1-1][c1-1]
            return res 

        for r in range(rows):
            for c in range(cols):
                r1 = A[r][c][0]
                c1 = A[r][c][1]
                r2 = A[r][c][2]
                c2 = A[r][c][3]
                B[r][c] = helper(r1,c1,r2,c2,dp)
        return (B)

    def longestArithSeqLength(self, A):
       
        d = defaultdict(list)
        maxn = 2
        for i in range(0,len(A)):
            for j in range(i+1,len(A)):
                diff = A[j]-A[i]
                s = (diff, A[i])
                if s in d:
                    d[s] += 1
                    maxn = max(maxn, d[s])
                    d[(diff, A[j])] = d[s]
                else:
                    d[(diff, A[j])] = 2
        return maxn    

    def countSquares(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        d = defaultdict(int)
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    continue
                if matrix[r][c] == 1:
                    d[1] += 1
                if r-1 >= 0 and c-1 >= 0:
                    matrix[r][c] = matrix[r][c]+min(matrix[r-1][c], matrix[r-1][c-1], matrix[r][c-1])
                    if matrix[r][c]!=1:
                        d[matrix[r][c]] +=1
        print(matrix) 
        print(d)  
        print(sum(d.values()))


    def countBits(self, nums):
        result = [0]*(nums+1)
        if nums == 0:
            return [0] 
        if nums == 1:
            return [0,1]
        result[0] = 0 
        result[1] = 1 
        for i in range(2,nums+1):
            if i%2 == 0:
                result[i] = result[i//2]
            else:
                result[i] = 1+ result[i//2]
        return result

def solve_knapsack_using_combination(profits, weights, capacity):

    result = []
    maxProfit = [0]
    def dfs(i, combination,collection, d):
        if len(combination) == d:
            if sum(combination) <= capacity:
                maxProfit[0] = max(maxProfit[0], sum(collection) )
                result.append(combination)
        else:
            for j in range(i, len(weights)):
                dfs(j+1, combination+[weights[j]], collection+[profits[j]], d)

    for l in range(len(weights)+1):
        dfs(0, [], [], l)

    print(result)
    print(maxProfit[0])

print(solve_knapsack_using_combination([1, 6, 10, 16], [1, 2, 3, 5], 7))
print(solve_knapsack_using_combination([1, 6, 10, 16], [1, 2, 3, 5], 6))

def solve_knapsack_using_recursion(profits, weights, capacity):
    
    @lru_cache
    def helper(currIndex, remaining_capacity):
        if remaining_capacity <= 0 or currIndex >= len(profits):
            return 0
        profit1 = 0 
        if weights[currIndex] <= remaining_capacity:
            profit1 = profits[currIndex] + helper( currIndex+1, remaining_capacity-weights[currIndex])
        profit2 = helper( currIndex+1, remaining_capacity)
        
        return max(profit1, profit2)

    return helper(0, capacity)

print(solve_knapsack_using_recursion([1, 6, 10, 16], [1, 2, 3, 5], 7))
print(solve_knapsack_using_recursion([1, 6, 10, 16], [1, 2, 3, 5], 6))



def can_partition(nums):
    summ = sum(nums)
    if summ%2 != 0:
        return False 
    target = summ//2
    
    @lru_cache
    def helper(i, remaining_sum ):
        if remaining_sum == 0:
            return True
        if i >= len(nums):
            return False

        if nums[i] <= remaining_sum:
            helper(i+1, remaining_sum-nums[i])
        
        return helper(i+1, remaining_sum)

    return helper(0, target)

def can_partition_dp(nums):
    summ = sum(nums)
    target = summ//2 
    if  summ%2 == 1:
        return False 
    dp = [[ 0 for j in range(target+1)] for i in range(len(nums))]
    print(dp)
        
    for i in range(1, len(nums)):
        
    return dp[-1][-1]

can_partition_dp([1,2,3,4])




sol = Solution()
A = [20,1,15,3,10,5,8]
print(bin(8).replace("0b",""))
print(int(bin(8), 2))
print(sol.countBits(12))
# print(sol.longestArithSeqLength(A))
matrix = [  [0,1,1,1],
            [1,1,1,1],
            [0,1,1,1]
        ]
sol.countSquares(matrix)


# grid = [[1,2,3],[4,5,6],[7,8,9]]
# sol.matrixBlockSum(grid, 2)

# print(sol.minDays(bloomDay = [1,10,3,10,2], m = 3, k = 1))

# print(sol.isPossibleDivide(nums = [1,2,3,3,4,4,5,6], k=4))
# print(sol.findTheDistanceValue([1,4,2,3], [-4,-3,6,10,20,30], 3))
# print(sol.kidsWithCandies(candies = [2,3,5,1,3], extraCandies = 3))
# print(sol.deckRevealedIncreasing([17,13,11,2,3,5,7]))
# print(sol.pancakeSort([3,2,4,1]))

# start = time.time()
# sol.minCostClimbingStairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1])
# end = time.time()
# print(end - start)


# start = time.time()
# sol.minCostClimbingStairsDP([1, 100, 1, 1, 1, 100, 1, 1, 100, 1])
# end = time.time()
# print(end - start)

# start = datetime.datetime.now()
# print(sol.climbStairs(6))
# end = datetime.datetime.now()
# print(start, end)
# print(end - start)

# start = datetime.datetime.now()
# print(sol.climbStairs2(6))
# end = datetime.datetime.now()
# print(start, end)
# print(end - start)


# start = datetime.datetime.now()
# print(sol.lengthOfLIS([1,3,6,7,9,4,10,5,6]))
# end = datetime.datetime.now()
# print(start, end)
# print(end - start)

# start = datetime.datetime.now()
# print(sol.lenOfLIS([1,3,6,7,9,4,10,5,6]))
# end = datetime.datetime.now()
# print(start, end)
# print(end - start)