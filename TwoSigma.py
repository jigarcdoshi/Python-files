import collections
from itertools import permutations
import re
from collections import defaultdict 

def isValidRange(cordinate):
    l = len(cordinate)
    X, Y  = cordinate[1:l-1].split(", ")
    X = float(X)
    Y = float(Y)
    return (-90 <= X <= 90 and -180 <= Y <= 180)

def isValidCordinates(cordinates):
    pattern = re.compile(r'^\(([+-]?[1-9]\d*(?:\.\d+)?), ([+-]?[1-9]\d*(?:\.\d+)?)\)$')
    result = []
    for cordinate in cordinates:
        match = re.match(pattern, cordinate)
        if match == None or not (isValidRange(cordinate)):
            result.append(False)
        else:
            result.append(True)
    print(result)
    
isValidCordinates(['(90, 180)', '(+90, +180)', ' (90, 180)', '(90.0, 180.1)', '(85S, 95W)'])

def isValidPattern():
    pattern = re.compile(r'^GTTB[0-9]{13}$')
    line = "GTTB8627828778253"
    match = re.match(pattern, line )
    print(match)


isValidPattern()


A = [1,2,3]
B = [2, 4]

def binarySearchPos(nums, target):
    l = 0 
    r = len(nums)-1
    if target < nums[0]:
        print(0)
        return 0
    if target > nums[-1]:
        print(len(nums))
        return len(nums)
    while l+1 < r:
        mid = (l+r)//2
        print("l=", l, "r=",  r)
        print("processing mid=", nums[mid])
        if nums[mid] == target:
            while nums[mid]==target:
                mid+=1 
            return mid
        if nums[mid]<target:
            l = mid
        else:
            r = mid
    print(l, r)
    return l

def football(A, B):
    result = []
    A = sorted(A)
    for i in range(len(B)):
        pos = binarySearchPos(A, B[i])
        result.append(pos)
    return result

print(football(A, B))

def funWithPalindrome(S):
    combination = dict()
    def allPermutations(sub):
        max = [float("-inf")]
        def helper(idx, l, curr):
            if len(curr) == l: 
                if curr == curr[::-1]:
                    if curr not in combination:
                        combination[curr] = len(curr)
                    if len(curr) >= max[0]:
                        max[0] = len(curr)
            else:
                for j in range(idx+1, len(sub)):
                    helper(j, l, curr+sub[j])
        
        for l in range(1, len(sub)+1):
            for i in range(len(sub)):
                helper(i, l, sub[i])
        
        return max[0]

    result = float("-inf")
    for i in range(len(S)):
        l1 = 1 
        l2 = 1
        l1 = allPermutations(S[:i+1])
        l2 = allPermutations(S[i+1:])
        if l1*l2 >= result:
            result = l1*l2 
    print(combination, result)
    return result 

funWithPalindrome("axbawbaseksqke")



def missingWord(s, t):
    d = defaultdict(list)
    s = s.split()
    t = t.split()
    result = []
    for idx, word in enumerate(s):
        d[word].append(idx)
    
    for word in t:
        if word in d:
            d[word].pop(0)
            if not len(d[word]):
                d.pop(word, None)

    for idx, word in enumerate(s):
        if word not in d:
            continue
        if word in d and d[word][0] != idx:
            continue 
        if word in d and d[word][0] == idx:
            result.append(word)
            d[word].pop(0)
            if not len(d[word]):
                d.pop(word, None)
        
    print(result)

s = "I like eating cheese do you like cheese"
t = "like cheese"
missingWord(s, t)

s = "I use HackerRank to be a better programmer and to practice"
t = "HackerRank to practice"
missingWord(s, t)


s = "astring"
print("".join(sorted(s)))

def subStrings(s):
    dv = defaultdict(int)
    dc = defaultdict(int)
    vowels = list("aeiou")
    consonents = list("bcdfghjklmnpqrstvwxyz")
    
    for letter in vowels:
        dv[letter] = 0
    for letter in consonents:
        dc[letter] = 0 

    result = []
    def helper(idx, l, combination):
        if len(combination) == l:
            if combination[0] in dv and combination[-1] in dc:
                result.append("".join(combination))
        else:
            for j in range(idx+1, len(s)):
                helper(j, l, combination+[s[j]])
    
    for l in range(len(s)+1):
        for i, letter in enumerate(s):
            helper(i, l ,[s[i]])
    print(sorted(result))


subStrings("abc")

s1 = "999" 
s2 = "999" 


def multiply(s1: str, s2: str) -> str:

    if len(s1) <= len(s2):
        smaller, larger = s1, s2 
    else:
        smaller, larger = s2, s1

    multiplier = 1
    finalsum = 0
    for c in reversed(smaller):
        carry = 0
        secondmultiplier = 1
        sum = 0
        for d in reversed(larger):
            res = (ord(c)-ord('0')) * (ord(d)-ord('0')) + carry
            q = (res%10)
            sum = q*secondmultiplier + sum
            carry = res//10 
            secondmultiplier = secondmultiplier*10
        sum = sum + (carry*secondmultiplier)
        finalsum = finalsum + sum*multiplier
        multiplier = multiplier*10

    return str(finalsum)

print(multiply(s1, s2))

def climbingStairs( n ):
    def dp(i):
        if i <= 2:
            return i
        else:
            if i not in memo:
                memo[i] = dp(i-1)+dp(i-2)
            return memo[i]

    memo = {}
    return dp(n)

def climbingStairs2(n):
    dp = [0]*(n+1)
    print(dp)
    dp[0] = 0
    dp[1] = 1
    dp[2] = 2 
    for i in range(3,n+1):
        dp[i] = dp[i-1]+dp[i-2]

    return dp[n]


print(climbingStairs(10))
print(climbingStairs2(10))


def houseRobber( nums ):

    dp = [0]*(len(nums))
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1]) 
    for i in range(2, len(nums)):
        dp[i] = max(dp[i-1], dp[i-2]+nums[i])
    return dp[-1]

cost = [1,100,1,1,1,100,1,1,100,1] 
def minCostToClimbStairs(cost):
    dp = [0]*len(cost)
    dp[0] = cost[0]
    dp[1] = cost[1]
    for i in range(2, len(cost)):
        dp[i] = cost[i] + min(dp[i-1], dp[i-2])
    return dp[-1]
    
print(minCostToClimbStairs(cost))

from functools import reduce
from functools import lru_cache
def sumR(x,y):
    return x+y

arr = [1,2,3,4,5]
print(reduce(sumR, arr, 10))


def maximumScoreMultiplication( nums, multipliers ):
    @lru_cache
    def dp( i, left, right):
        if i == len(multipliers):
            return 0
        else:
            op1 = multipliers[i]*nums[left] + dp(i+1, left+1, right)
            op2 = multipliers[i]*nums[right] + dp(i+1, left, right-1)
            return max(op1, op2)
    return dp( 0, 0, len(nums)-1)

nums = [-5, -3, -3, -2, 7, 1]
multipliers = [-10, -5, 3, 4, 6]

print(maximumScoreMultiplication(nums, multipliers))

def maximumScoreMultiplication2(nums, multipliers):
    n = len(nums)
    m = len(multipliers)
    dp = [[0]*(m+1)  for _ in range(m+1)]
    print(dp)

    for i in range(m - 1, -1, -1):
        for left in range(i, -1, -1):
            mult = multipliers[i]
            right = n - 1 - (i - left)
            dp[i][left] = max(mult * nums[left] + dp[i + 1][left + 1], 
                                mult * nums[right] + dp[i + 1][left])
    print(dp)
                            
maximumScoreMultiplication2(nums, multipliers)


def longestCommonSubSequence(text1, text2):
    
    @lru_cache
    def recur(m, n):
        if m == 0 or n == 0:
            return 0
        else:
            if text1[m-1] == text2[n-1]:
                return 1+recur(m-1, n-1)
            else:
                return max( recur(m, n-1), recur(m-1,n) )
    
    return recur( len(text1), len(text2) )

def longestCommonSubSequence2( text1, text2 ):
    m = len(text1)
    n = len(text2)
    dp = [ [0]*(n+1) for _ in range(m+1) ]
    for j in range(n-1, -1, -1):
        for i in range(m-1, -1, -1):
            if text2[j] == text1[i]:
                dp[i][j] = 1+dp[i+1][j+1]
            else:
                dp[i][j] = max( dp[i+1][j], dp[i][j+1] ) 
    print(dp)
    print(dp[0][0])

print(longestCommonSubSequence( "abcxdgh", "abexdfhr"))

longestCommonSubSequence2( "abcde", "ace")


def maximalSquare(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    dp = [[0 for _ in range(cols+1) ] for _ in range(rows+1)]
    maxsquare = 0
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r-1][c-1] == "1":
                dp[r][c] = 1 + min(dp[r-1][c], dp[r][c-1], dp[r-1][c-1])
                maxsquare = max( maxsquare, dp[r][c])
    return maxsquare*maxsquare

matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
# matrix = [["0","1"],["1","0"]]
print( maximalSquare( matrix ) ) 


def maximalSquareRecursion( matrix ):
    rows = len(matrix)
    cols = len(matrix[0])
    cache = {}
    
    def recur(r, c):
        if r >= rows or c >= cols:
            return 0
        if (r,c) not in cache:
            down  = recur( r+1, c   )
            right = recur( r, c+1   )
            diag  = recur( r+1, c+1 )

            cache[(r,c)] = 0 
            if matrix[r][c] == "1":
                cache[(r,c)] = 1 + min( down, right, diag)
        return cache[(r,c)]

    recur(0, 0)
    return (max(cache.values()) ** 2)
print("Hi")
print(maximalSquareRecursion(matrix))



def minDifficulty(jobDifficulty, d):
    n = len(jobDifficulty)
    # If we cannot schedule at least one job per day, 
    # it is impossible to create a schedule
    if n < d:
        return -1
    
    hardest_job_remaining = [0] * n
    hardest_job = 0
    for i in range(n - 1, -1, -1):
        hardest_job = max(hardest_job, jobDifficulty[i])
        hardest_job_remaining[i] = hardest_job
    print(hardest_job_remaining)

    def dp(i, day ):
        if day == d:
            return hardest_job_remaining[i]


minDifficulty([6,5,4,3,7,1], 3)

def coinChange(coins, amount):
    dp = [ [float('inf')  for _ in range(amount+1)]  for _ in range(len(coins)+1)]
    for i in range(len(coins)+1):
        dp[i][0] = 0
    for i in range(1, len(coins)+1):
        for j in range(1, amount+1):
            if j < coins[i-1]:
                dp[i][j] = dp[i-1][j]
            else:
                dp[i][j] = min( dp[i-1][j], 1+dp[i][j-coins[i-1]])
    
    print(dp)
    return dp[len(coins)][amount]
    

def coinChange2(coins, amount):
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        
        for coin in coins:
            for x in range(coin, amount + 1):
                dp[x] = min(dp[x], dp[x - coin] + 1)
        return dp[amount] if dp[amount] != float('inf') else -1 

coins = [1,2,5]
amount = 11
coinChange( coins, amount)


def wordBreak(s, wordDict):
#       [ ' ' n  e  e  t  c  o  d  e]
#  dp = [  T, F, F, F, F, F, F, F  F] 
    dp = [False] * len(s)+1
    dp[0] = True

    for i in range(1, len(s)+1):
        for j in range(i-1, -1, -1):
            if dp[j] and s[j:i] in wordDict:
                dp[i] = True
    
    return dp[len(s)]

# Best time to buy and sell stock
def maxProfit(prices):
    currentMin = float("inf")
    maxProfit = 0 

    for price in prices:
        if price < currentMin:
            currentMin = price
        else:
            maxProfit = max(maxProfit, price-currentMin)
    return maxProfit

# Best time to buy and sell with multiple transactions 
def maxProfit2(prices):
    #      [7, 1, 5, 3, 6, 4]
    # dp = [0, 0, 4, 4, 7, 7]


    dp = [0]*len(prices)
    l = len(prices)
    for i in range(1, l):
        if prices[i] < prices[i-1]:
            dp[i] = dp[i-1]
        else:
            dp[i] = prices[i] - prices[i-1]+dp[i-1]
    
    return dp[-1]

# Best Time to buy and sell Stock III

def maxProfit3(prices):
    left_profits = [0] * len(prices)
    right_profits = [0] * (len(prices)+1)

    left_min = prices[0]
    right_max = prices[-1]

    for i in range(1,len(prices)):
        left_profits[i] = max(left_profits[i-1], prices[i]-left_min)
        left_min = min(left_min, prices[i])

    for i in range(len(prices)-1, -1, -1):
        right_profits[i] = max(right_profits[i+1], right_max-prices[i])
        right_max = max(right_max, prices[i])

    print(left_profits)
    print(right_profits)
    maxProfit = 0 
    for i in range(0, len(prices)):
        maxProfit = max(maxProfit, left_profits[i]+right_profits[i+1])

    return maxProfit
maxProfit3([7,1,5,3,6,4])
print(maxProfit3([3,3,5,0,0,3,1,4]))


def maximumProfit4(prices, k):

    @lru_cache
    def recur( transactions, idx, bought):
        if transactions == k or idx == len(prices):
            return 0
        #process current node
        maxProfit = recur(transactions, idx+1, bought)

        if bought:
            # process left child i.e. if bought in previous setp, sell now and check profit 
            maxProfit = max( maxProfit, recur(transactions+1, idx+1, False) + prices[idx]) 
        else:
            # process right child
            maxProfit = max( maxProfit, recur(transactions, idx+1, True)- prices[idx])
        
        return maxProfit

    transactions = 0 
    idx = 0 
    bought = False
    maxProfit  = recur(transactions, idx, bought)
    return maxProfit


print(maximumProfit4([3,2,6], 2))

from collections import defaultdict
def intersectionArrays(nums1, nums2):
    d = defaultdict(bool)
    if len(nums1) < len(nums2):
        small, large = nums1, nums2 
    else:
        small, large = nums2, nums1
    for i in small:
        d[i] = False
    for i in large:
        if i in d:
            d[i] = True
    result = []
    for i, v in d:
        if d[i] == True:
            result.append(i)
    return result

def powerOfTwo(n):
    return n > 0 and ( n & (-n) == n )

def powerOfFour(n):
    m = n & (-n)
    if not powerOfTwo(m):
        return False
    j = 0 
    while j < 32:
        y = ( (m >> j) & 1) 
        print(y)
        if y == 1: 
            if j % 2 == 0 :
                return True
            else:
                return False
        j+=1
    return False
powerOfFour(4)

def groupAnagrams(strs):
    d = collections.defaultdict(list)
    for s in str:
        d["".join(sorted(s))].append(s)
    return list(d.values())

def connectedProvinces(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    d = defaultdict(list)
    for r in range(rows):
        d[r] = []
        for c in range(cols):
            if r == c:
                continue
            else:
                if matrix[r][c] == 1:
                    d[r].append(c)
    print(d)


    visited = []
    count = 0 

    def dfs(node):
        if node in visited:
            return 
        else:
            visited.append(node)
            for i in d[node]:
                if i in visited:
                    continue
                dfs(i)


    for node in d.keys():
        if node not in visited:
            count += 1
            dfs(node)
    
    return count

print(connectedProvinces([[1,1,1], [0,1,0], [0,0,1]]))


def gameOfLife(board):
    rows = len(board) 
    cols = len(board[0])

    newState = [[0 for _ in range(cols)] for _ in range(rows)]

    def getnewState(r, c, currState):
        dr = [1, 0, -1,  0, 1, -1, 1, -1]
        dc = [0, 1,  0, -1, 1, -1, -1, 1]
        liveNeighbors = 0
        for i in range(8):
            rr = r + dr[i] 
            cc = c + dc[i]
            if rr < 0 or rr >= rows or cc < 0 or cc >=cols:
                continue
            if board[rr][cc] == 1:
                liveNeighbors+=1 
        if board[r][c] == 1:
            if liveNeighbors < 2:
                return 0
            if liveNeighbors == 2 or liveNeighbors == 3:
                return 1
            if liveNeighbors > 3:
                return 0 
        elif board[r][c] == 0:
            if liveNeighbors == 3:
                return 1 
            else:
                return board[r][c]


    for r in range(rows):
        for c in range(cols):
            newState[r][c] = getnewState(r, c, board[r][c])

    print(newState)

board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
gameOfLife(board)


def longestStringChain(words):
    words = sorted(words)
    d = {}
    answer = 1
    for word in words:
        for i in range(len(word)):
            sub = word[:i]+word[i+1:]
            if sub in d:
                d[word] = d[sub]+1
                answer = max(answer, d[word])
        if word not in d:
            d[word] = 1
    return answer


def permutation(arr):
    result = [] 
    def permute( i, perm ):
        if len(perm) == len(arr):
            result.append(perm)
            return 
        for j in range(len(arr)):
            if j == i or arr[j] in perm:
                continue
            permute(j, perm+[arr[j]])

    for i  in range (len(arr)):
        permute(i, [arr[i]] )
    print(result)


def permutations(arr):
    if len(arr) == 0: 
        return []
    if len(arr) == 1:
        return [arr]
    l = [] 
    for i in range(len(arr)):
        m = arr[i]
        remlst = arr[:i] + arr[i+1:]
        for p in permutations(remlst):
            l.append([m] + p)
    return l 

for p in permutations([1,2,3,4]):
    print(p)


def combinations(arr, d):
    result = [] 
    def combination(i, comb, l):
        if len(comb) == l:
            result.append(comb)
            return 
        else:
             for j in range(i, len(arr)):
                 combination(j+1,comb+[arr[j]], l) 

    # for i in range(len(arr)):
    for l in range(len(arr)+1):
        combination(0, [], l)
        # print(result)
    print(result)


arr = [1,2,3,4] 
combinations(arr, 3)


# s1 = 1,e1 = 3
# s2 = 2, e2 = 4
def mergeIntervals(intervals):
    intervals = sorted(intervals)
    print(intervals)
    result = []
    for s2,e2 in intervals:
        if len(result) < 1:
            result.append([s2,e2])
        else:
            s1,e1 = result.pop()
            if s2 <= e1:
                result.append([min(s1,s2), max(e1,e2)])
            else:
                result.append([s1,e1])
                result.append([s2,e2])
    print(result)

mergeIntervals( [[2,4],[1,3], [5,10], [6,13]] )

arr = [1,2,3,4]
# a = arr[0:2]
# print(a)
print(sum([1,2,3,4,5]))


def maximumSum(arr):
    maxsum = float("-inf")
    for i in range(len(arr)):
        for j in range(i,len(arr)):
            sumij = sum(arr[i:j])
            k=i
            while k <= j:
                maxsum = max(maxsum, sumij-arr[k])
                k+=1
    print(maxsum)

arr = [1,-2,0,3]
maximumSum(arr)

def max_sub_array_of_size_k(k, arr):
    i = 0 
    result = float("-inf")
    temp_sum = sum(arr[0:k])
    i = 1
    while i <= len(arr)-k:
        j = i+k-1
        temp_sum=temp_sum-arr[i-1]+arr[j]
        result = max(result, temp_sum)
        i=i+1
    return result 

arr = [2, 1, 5, 1, 3, 2]
k=3 
print(max_sub_array_of_size_k(k, arr))

def maxSubarraySumCircular(nums):
    # we will find maxSumSubarray using Kadanes Algo 
    # we will find minSumSubArray using Kadanes Algo 
    # we will find total_sum of array 
    # we will find max element ( if all elements are negative then solution is [MaxElement] )
    # MaxsubArray  -> max ( maxSumSubarray, total_sum - minsumSubarray)
    negative = [i<0 for i in nums ]
    if all(negative):
        return max(nums)

    currsum = 0
    maxsum = float("-inf")
    currminsum = 0
    minsum = float("inf")
    totalsum = 0
    for i in range(len(nums)):
        totalsum += nums[i]
        currsum = max( nums[i], currsum+nums[i])
        maxsum = max( maxsum, currsum )
        currminsum = min( nums[i], currminsum+nums[i])
        minsum = min(minsum, currminsum)
    
    result = max( maxsum, totalsum-minsum)
    return result

maxSubarraySumCircular([1,-2,3,-2])


nums = [2, 1, 5, 2, 3, 2]
K =7


def minimumSizeSubarraySumGreaterEqualsK(nums, k):
    # variable length sliding window approach
    l = 0 
    r = l+1
    minSize = float("inf")
    currsum = float("-inf") 
    while l < len(nums) and r < len(nums):
        currsum = sum(nums[l:r+1])
        if currsum < k:
            r=r+1 
        if currsum >= k:
            minSize = min(minSize, r-l+1)
            l=l+1
    return minSize

print(minimumSizeSubarraySumGreaterEqualsK(nums, K ))


def longestStringWithKDistinctCharacters(str, k):
    d = defaultdict(int)
    l = 0
    r = l
    maxlen = 0 
    while l < len(str) and r < len(str):
        d[str[r]] += 1
        while len(d) > k:
            d[str[l]] -= 1
            if d[str[l]] == 0:
                del d[str[l]]
            l = l+1
        maxlen = max(maxlen, r-l+1)
        r = r+1 
    return maxlen

str = "araaci"
k = 2
print(longestStringWithKDistinctCharacters(str, k))


def longestStringWithAllDistinctChars(s):
    l = 0 
    r = l
    maxlen = 0
    d = collections.defaultdict(int)
    for r in range(len(s)):
        while s[r] in d:
            del d[s[l]]
            l=l+1
        d[s[r]]+=1
        maxlen = max(maxlen, r-l+1)

    return maxlen 
s = "aabccbb"
print(longestStringWithAllDistinctChars(s))

# Longest Substring with Same Letters after Replacement
def longestSubStrWithSameLetersAfterKReplacement(s, k ):

    maxlen = 0  
    l = 0 
    r = l
    frequency_map = defaultdict(int)
    max_char_freqency = 0 
    for r in range(len(s)):
        frequency_map[s[r]] += 1
        max_char_freqency = max( max_char_freqency, frequency_map[s[r]])

        while ( r-l+1-max_char_freqency) > k:
            frequency_map[s[l]] -= 1
            l=l+1 
        maxlen = max(maxlen, len(r-l+1))

    return maxlen


# Pair with trget Sum   
from collections import defaultdict
def pairWithTargetSum(nums, target):
    d = defaultdict(int) 
    for i, v  in enumerate(nums):
        if target-v in d:
            return [i, d[target-v]]
        d[v] = i 
    return [-1,-1]

def pair_with_targetsum(arr, target_sum):
    l = 0 
    r = len(arr)-1
    while l<r:
        curr_sum = arr[l]+arr[r]
        if curr_sum < target_sum:
            l=l+1
        elif curr_sum > target_sum:
            r=r-1
        else:
            return [l,r]
    return [-1, -1]

print(pair_with_targetsum([1, 2, 3, 4, 6], 6))


def removeDuplicatesInPlace(arr):
    if len(arr) <= 1:
        return(len(arr))
    pos = 1 
    for r in range(1,len(arr)):
        if arr[r]!=arr[pos-1]:
            arr[pos] = arr[r]
            pos = pos+1 
        
    return (pos)

print(removeDuplicatesInPlace([2,3,3,3,6,9,9]))

def remove_k_element(arr, key):
    pos = 0 
    for i in range(len(arr)):
        if arr[i] != key:
            arr[pos]=arr[i]
            pos+=1 
    return pos 

print(remove_k_element([2, 11, 2, 2, 1], 2))


def make_squares(nums):

    l = 0 
    r = len(nums)-1
    result = []
    while l <= r:
        left = nums[l]*nums[l]
        right = nums[r]*nums[r]
        if left > right:
            result.append(left)
            l=l+1
        else:
            result.append(right)
            r=r-1 
    print(result)
    return result[::-1]

make_squares([-2,-1,0,2,3])

arr = [-3, 0, 1, 2, -1, 1, -2]
def search_triplets(arr):
    triplets = []
    def search_pair( target, nums ):
        d = {}
        pairs = set()
        for i in nums:
            if target - i in d:
                a,b = sorted([target-i, i])
                pairs.add((a,b))
            d[i] = True
        return pairs
    
    for i, v in enumerate(arr):
       pairs = search_pair(-v, arr[i+1:])
       if len(pairs):
           for a,b in pairs:
               triplets.append([v, a, b])
    return triplets

print(search_triplets(arr))


def triplet_with_smaller_sum(nums, target):
    result = []
    def dfs(i, combination, d):
        if len(combination) == 3:
            if sum(combination) < target:
                result.append(combination)
        else:
            for j in range(i+1, len(nums)):
                dfs(j, combination+[nums[j]], d-1) 

    for i in range(len(nums)):
        dfs(i, [nums[i]], 3)

    print(result)
    return result

triplet_with_smaller_sum([-1, 4, 2, 1, 3], target=5 )


def find_subarrays_with_product_less_thank_k( arr, target):
    
    result = []
    l = 0
    for l in range(len(arr)):
        product, subarray  = arr[l], [arr[l]]
        r = l
        while product < target and r < len(arr):
            result.append(subarray)
            r=r+1
            if r >= len(arr):
                break
            else:
                product, subarray = product*arr[r], subarray+[arr[r]]
    
    return result

print(find_subarrays_with_product_less_thank_k([2, 5, 3, 10], target=30 ))
print(find_subarrays_with_product_less_thank_k([8, 2, 6, 5], target=50  ))

class Node(object):
    def __init__(self, val):
        self.val = val 
        self.next = None 

def createLinkedList(arr):
    head = None
    for i,v in enumerate(arr):
        temp = Node(v)
        if i == 0:
            head = temp
        else:
            curr = head 
            while curr.next:
                curr=curr.next
            curr.next = temp
    return head

def printLinkedList(head):
    curr = head 
    while curr.next:
        print(curr.val, end="->")
        curr = curr.next 
    print(curr.val)

arr = [1,2,3,4,5,6]
printLinkedList(createLinkedList(arr))

def has_cycle(head):
    slow = head 
    fast = head
    while fast and fast.next:
        fast = fast.next.next
        slow = slow.next 
        if slow == fast:
            return True
    return False


def happyNumber(num):
    
    def find_square_sum(num):
        sum = 0 
        while num > 0:
            digit = num%10
            sum += digit*digit
            num = num // 10
        print(sum)
        return sum 

    d = {}
    while True:
        num = find_square_sum(num)
        if num in d:
            return True if num == 1 else False
        d[num] = True

print(happyNumber(23))    

print(happyNumber(12))    

def find_middle_node(head):
    onejump = head 
    twojump = head 
    while twojump and twojump.next:
        twojump = twojump.next.next 
        onejump = onejump.next 
    return onejump.val 
head  = createLinkedList([1,2,3,4,5])
print(find_middle_node(head))

head  = createLinkedList([1,2,3,4,5,6])
print(find_middle_node(head))


def find_pairs(nums, target):
    nums.sort()
    l = 0 
    r = len(nums)-1
    result = set() 
    while l < r:
        curr_sum = nums[l] + nums[r]
        if curr_sum == target:
            result.add((nums[l], nums[r]))
            l = l+1 
            r = r-1 
        elif curr_sum < target:
            l = l+1 
        else:
            r = r-1
    return result

# Input: [-3, 0, 1, 2, -1, 1, -2]
# Output: [-3, 1, 2], [-2, 0, 2], [-2, 1, 1], [-1, 0, 1]
def triple_sum_to_zero(nums):
    nums.sort()
    result_set = set()
    for i, v in enumerate(nums):
        pairs = find_pairs(nums[i+1:], -v)
        if len(pairs):
            for a, b in  pairs:
                result_set.add((v, a, b) )
    return result_set

nums= [-3, 0, 1, 2, -1, 1, -2]
print(triple_sum_to_zero(nums))

def quadraple_sum_to_target(nums, target):
    result = [] 
    index_set = set()
    def dfs(i, combination, combination_idx):
        if len(combination) == 4:
            if sum(combination) == target:
                if tuple(sorted(combination_idx)) not in index_set:
                    print(tuple(sorted(combination_idx)))
                    result.append(combination)
                    index_set.add(tuple(sorted(combination_idx)))
        else:
            for j in range(i+1, len(nums)):
                dfs(j, combination+[nums[j]], combination_idx+[j] )
    
    for i, v  in enumerate(nums):
        dfs(i, [v], [i])
    return result

print(quadraple_sum_to_target([4, 1, 2, -1, 1, -3], 1))


def palindromeLinkedList(head):
    curr = head 
    isPalindrome = False 

    def reverseList(node):
        prev = None
        while node:
            next = node.next
            node.next = prev
            prev = node 
            node = next
        return prev

    # using slow and fast pointers we can find middle of list 
    slow = head 
    fast = head 
    prev = head
    while fast and fast.next:
        prev = slow 
        slow = slow.next 
        fast = fast.next.next
    
    # at this point slow pointer will be positioned at middle node. 
    # we can now reverse the list from slow pointer node 
    head_second_half = reverseList(slow)
    if fast is not None and fast.next is None:
        slow.next = None 
    if fast is None:
        prev.next = None
    
    while (head is not None and head_second_half is not None):
        if head.val != head_second_half.val:
            return False 
        head = head.next 
        head_second_half = head_second_half.next
    
    if head is None and head_second_half is None:
        return True 
    else:
        return False

arr = [2,4,2]
print(palindromeLinkedList (createLinkedList(arr)))
arr = [2,4,4,2]
print(palindromeLinkedList (createLinkedList(arr)))
arr = [2,4,6,2]
print(palindromeLinkedList (createLinkedList(arr)))

def insertInterval(intervals, newInterval):
    result = []
    last_interval = intervals[-1]
    if last_interval[1] < newInterval[0]:
        return intervals.append(newInterval)

    def merge_intervals(new_intervals):
        start = new_intervals[0][0]
        end = new_intervals[0][1]
        for i in range(1, len(new_intervals)):
            interval = new_intervals[i]
            if end > interval[0]:
                end = max(end, interval[1])
            else:
                result.append([start, end])
                start = interval[0]
                end = interval[1]
        result.append([start, end])
    

    for i, curr_interval in enumerate(intervals):
        if curr_interval[1] < newInterval[0]:
            result.append(curr_interval)
        else:
            new_intervals = [newInterval]+intervals[i:]
            merge_intervals(new_intervals)
            break
            
    return result 

print(insertInterval( [[1,3], [5,7], [8,12]], [4,10] ))


def intersection(intervals_a, intervals_b):
    result = []
    # corner cases ... 
    i = 0 
    j = 0 

    while i < len(intervals_a) and j < len(intervals_b):
        ia = intervals_a[i]
        ib = intervals_b[j]

        if (ib[0] <= ia[0] <= ib[1]) or ( ib[0] < ia[1] < ib[1]) or \
            (ia[0] <= ib[0 <= ia[1]]) or ( ia[0] <= ib[1] <= ia[1]):
            result.append( max(ia[0], ib[0]), min(ia[1], ib[1]) )
        if ia[1] < ib[1]:
            i+=1 
        else:
            j+=1 
    return result 

import heapq as hq

def minimumMeetingRooms(intervals):
    # [[1,4], [2, 5], [3,6], [7,9] [8,10]]
    # | - - - - - - - - - - |
    #   |-----|  <- Room 1
    #     |-----| <- Room 2
    #                 |----|  <- Room 1
    # Once we get a meeting interval, we check the start time of meeting
    # with current lowest end time of previous meetings from hpqueue 
    # if new interval.start is greater than previous pop, then we don't increment 
    # the number of rooms, else 
    sorted(intervals)
    heap = [intervals[0][1]]
    hq.heapify() 
    for start, end in intervals:
        minimumMeetingTime =  hq.heappop(heap)
        if start < minimumMeetingTime:
            hq.heappush(min(minimumMeetingTime, end))
    return len(heap) 



def maxCPULoadTime(jobs):
    jobs.sort( key=lambda x: x[0])
    maxLoad = 0
    currLoad = 0 
    heap = []
    hq.heapify(heap)
    for j in jobs:
        while len(heap) and heap[0][0] < j[0]:
            currLoad = currLoad - heap[0][1]
            hq.heappop(heap)
        hq.heappush(heap, (j[1], j[2]))
        currLoad = currLoad+j[2]
        maxLoad = max( maxLoad, currLoad)
    
    return maxLoad


print(maxCPULoadTime([[6,7,10], [2,4,11], [8,12,15]]))


def find_employee_free_time(schedule):
    workingTime = []
    for employeeTime in schedule:
        for start,end in employeeTime:
            workingTime.append([start, end])
    
    workingTime.sort( key=lambda x:x[0])
    print(workingTime)

    def mergeIntervals( intervals ):
        result = [] 
        start = intervals[0][0]
        end  = intervals[0][1]
        for i in range(1, len(intervals)):
            interval = intervals[i]
            if end >= interval[0]:
                end = max(end, interval[1])
            else:
                result.append([start, end])
                start = interval[0]
                end = interval[1]
        result.append( [start, end ])
        return result

    # merge all working Time intervals
    mergedIntervals = mergeIntervals(workingTime)
    print( mergedIntervals )
    result = []
    if len(mergedIntervals) <= 1:
        return result 
    
    for i in range(len(mergedIntervals)-1):
        result.append( [mergedIntervals[i][1], mergedIntervals[i+1][0]])
    return result


print(find_employee_free_time( [[[1,3], [5,6]], [[2,3], [6,8]]] ))
print(find_employee_free_time( [[[1,3], [9,12]], [[2,4]], [[6,8]]] ))
print(find_employee_free_time( [[[1,3]], [[2,4]], [[3,5], [7,9]]] ))


def cyclic_sort(nums):
    for i in range(len(nums)):
        while nums[i] != i+1:
            temp = nums[nums[i]-1]
            nums[nums[i]-1] = nums[i] 
            nums[i] = temp 
    print(nums)

cyclic_sort( [3,1,5,4,2])


def missingNumbers(nums):
    l = len(nums)
    i = 0
    while i < len(nums):
        j = nums[i] - 1
        if nums[i] != nums[j]:
            nums[i], nums[j] = nums[j], nums[i]  # swap
        else:
            i += 1
        
    missingNumber = []
    for i,v in enumerate(nums):
        if v != i+1:
            missingNumber.append(i+1)

    print(missingNumber)

missingNumbers([2, 3, 1, 8, 2, 3, 5, 1])


def findDuplicate(nums): # not using extra space
    i = 0 
    while i < len(nums):
        if nums[i] != i+1:
            j = nums[i]-1 
            if nums[i]!=nums[j]:
                nums[i], nums[j] = nums[j], nums[i]
            else:
                return nums[i]
        else:
            i+=1 

    return -1

print(findDuplicate([1, 4, 4, 3, 2]))

def corruptPair(nums):
    i = 0 
    while i < len(nums):
        j = nums[i] - 1 
        if nums[j] != nums[i]:
            nums[j], nums[i] = nums[i], nums[j]
        else:
            i+=1 
    print(nums)
    for i in range(len(nums)):
        if nums[i] != i+1:
            return [nums[i], i+1]
    return [-1, -1]

print(corruptPair( [3, 1, 2, 5, 2] ))

def find_first_smallest_missing_positive(nums):
    i = 0 
    while i < len(nums):
        j = nums[i] - 1
        if nums[i] > 0  and nums[i] <= len(nums) and nums[j] != nums[i]:
            nums[j], nums[i] = nums[i], nums[j]
        else:
            i = i+1 
    print(nums)
    for i in range(len(nums)):
        if nums[i]!=i+1:
            return i+1 
    return -1     

print(find_first_smallest_missing_positive([-3, 1, 5, 4, 2]))
print(find_first_smallest_missing_positive([3, -2, 0, 1, 2]))
print(find_first_smallest_missing_positive([3, 2, 5, 1]))


def find_first_k_missing_positive(nums, k):
    i = 0 
    while i < len(nums):
        j = nums[i] - 1
        if nums[i] >0 and nums[i] <= len(nums) and nums[j]!=nums[i]:
            nums[i], nums[j] = nums[j], nums[i]
        else:
            i+=1
    print(nums)
    result = []
    candidate_numbers = []
    for i in range(len(nums)):
        if nums[i]!=i+1 and k > 0:
            result.append(i+1)
            if nums[i] > 0:
                candidate_numbers.append(nums[i])
            k=k-1
    maxpositive = nums[-1]
    while k > 0:
        maxpositive = maxpositive+1
        if maxpositive not in candidate_numbers:
            result.append(maxpositive)
            k=k-1 
    return result

# print(find_first_k_missing_positive([3, -1, 4, 5, 5], 3) )
print(find_first_k_missing_positive([2,3,4], 3))
# print(find_first_k_missing_positive([-2,-3,4], 2))

