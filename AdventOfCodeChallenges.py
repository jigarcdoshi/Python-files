from functools import cache

@cache
def Fibonnaci(n): 
    if n == 0: 
        return 0
    elif n == 1:
        return 1 
    else:
        return Fibonnaci(n-1) + Fibonnaci(n-2)

print(Fibonnaci(4))


def Fibonacci2(n): 

    dp = [0]*(n+1)
    dp[0] = 0 
    dp[1] = 1 
    for i in range(2,n+1): 
        dp[i] = dp[i-1]+ dp[i-2]

    return dp[-1]

print(Fibonacci2(3))
print(Fibonacci2(4))
print(Fibonacci2(5))
print(Fibonacci2(6))
print(Fibonacci2(7))


def climbingStairs(n): 
    if n == 0:
        return 0
    if n == 1:
        return 1 
    if n == 2:
        return 2
    dp = [-1]*(n+1)
    if n > 2:
        dp[0] = 0
        dp[1] = 1
        dp[2] = 2
    for i in range(3, n+1):
        dp[i] = dp[i-1] + dp[i-2]

    return dp[n] 


heights = [10, 20, 30, 10]
n = len(heights)


def frogJump(heights, n): 

    if n == 0:
        return 0 
    
    @cache
    def helper(i):
        if i <= 0:
            return 0
        
        left = helper(i-1) + abs(heights[i]- heights[i-1])
        right = float("inf")
        if i >=2:
            right = helper(i-2) + abs(heights[i] - heights[i-2])

        return min(left, right)
        

    return helper(n-1)

def frogJump2(heights, n):
    
    dp = [0] * (n)
    dp[0] = 0
    for i in range(1, n): 
        jumpOne = dp[i-1] + abs(heights[i]-heights[i-1])
        jumpTwo = float("inf")
        if i >= 2:
            jumpTwo = dp[i-2] + abs(heights[i]- heights[i-2])
        
        dp[i] = min (jumpOne, jumpTwo)

    return dp[n-1]

print( frogJump(heights, n) )


prices =  [ 2, 100, 150, 120]
def bestTimeToBuyAndSell(prices):
    if not len(prices) or len(prices) == 1:
        return 0 
    
    maxProfit = 0
    costPrice = prices[0] 

    for price in prices: 
        costPrice = min(price, costPrice)
        maxProfit = max( maxProfit, price-costPrice) 

    return maxProfit


def uniquePaths(m, n): 

    if m <= 0 or n <= 0:
        return 0 

    dp = [[-1 for _ in range(n)] for _ in range(m) ]

    def helper(i, j): 
        if i == 0 and j == 0: 
            return 1 
        if i < 0 or j < 0:
            return 0
        if dp[i][j] != -1:
            return dp[i][j] 
        up = helper(i-1, j)
        left = helper(i, j-1)
        dp[i][j] = up + left
        return dp[i][j] 

    
    return helper(m-1, n-1)


arr1 = [3,6,9,0,0]
arr2 = [4, 10]
n = len(arr2)
m = len(arr1) - len(arr2)

def mergeSortedArray(arr1, arr2 ):

    # Assuming both arrays have length
     
    i = m-1 
    j = n-1 
    k = len(arr1)-1 

    while j > 0: 
        if i >=0 and (arr1[i] >= arr2[j]):
            arr1[k] = arr1[i]
            i -= 1
        else:
            arr1[k] = arr2[j]
            j -= 1 
        k -= 1 

    return arr1 


def longestConsecutiveSequence(nums): 

    maxSequence = 0 
    numbers = set(nums)

    for i in numbers: 
        if i-1 not in numbers: 
            current = i 
            length = 1 

            while current+1 in numbers: 
                current += 1
                length += 1 

            maxSequence = max(length, maxSequence)

    return maxSequence


longestConsecutiveSequence([100, 4, 200, 1, 3, 2])

class Node(object): 
    def __init__(self, val): 
        self.val = val 
        self.next = None



def createLinkedList(arr): 
    temp = []
    for i in arr: 
        temp.append(Node(i))

    start = temp[0]
    for i in range(0, len(temp)-1): 
        temp[i].next = temp[i+1]

    return start 

list1 = createLinkedList([1,2,3,2,1])
def printLinkedList(node): 
    curr = node 
    while curr: 
        print(curr.val, end="->")
        curr = curr.next
    
printLinkedList(list1)


def medianLinkedList(node):
    
    slow = node 
    fast = node 
    prev = node
    while fast and fast.next: 
        fast = fast.next.next
        if(not fast):
            prev = slow 
        slow = slow.next
            
    if(fast):
        return slow.val 
    else:
        return float((slow.val + prev.val ) / 2)
    

print("-------------------------")
print( medianLinkedList(list1) )
print("\n")
list2 = createLinkedList([1,2,3,4])
printLinkedList(list2)
print("---------------------")
print( medianLinkedList(list2) )


def reverseLinkedList(node): 

    previous = None 
    curr = node
    reverStart = None
    while curr: 
        next = curr.next
        curr.next = previous
        previous = curr
        if not next:
            reverStart = curr
            break
        else:
            curr = next 

    return reverStart

reverseNode = reverseLinkedList(list1)
printLinkedList(reverseNode)

print("------------------------")
reverseNode = reverseLinkedList(list2)
printLinkedList(reverseNode)

    
def maximumMeeting(start, end): 
    intervals = [(start[i], end[i], i) for i in range(len(start)) ]
    print(intervals)

    intervals.sort(key=lambda interval:interval[1])
    print(intervals)

    meetings = [intervals[0]]
    for interval in intervals[1:]:
        begin= interval[0]
        if begin > meetings[-1][1]:
            meetings.append(interval)

    result = []
    for begin, finish, pos in meetings:
        result.append(pos)

    return result

start = [0, 3, 1, 5, 5, 8]
end =   [5, 4, 2, 9, 7, 9]

print( maximumMeeting(start, end)) 


grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
def numberOfIslands(grid):
    
    if not len(grid):
        return 0
        
    rows = len(grid)
    cols = len(grid[0])

    count = 0 
    visited = [[0 for _ in range(cols)] for _ in range(rows)]

    dr = [1, -1, 0,  0, 1, 1, -1, -1]
    dc = [0, 0,  1, -1, 1, -1, 1, -1]

    def dfs(r, c): 
        for i in range(len(dr)): 
            rr = r + dr[i]
            cc = c + dc[i]

            if (0 <= rr < rows and 0 <= cc < cols 
                and (not visited[rr][cc]) 
                and grid[rr][cc] == "1") :

                visited[rr][cc] = 1 
                dfs(rr,cc)



    for i in range(rows):
        for j in range(cols): 
            if not visited[i][j] and grid[i][j] == "1":
                visited[i][j] = 1 
                count += 1 
                dfs(i,j)

    return count



def longestSubArraySumValueLessThanK(nums, k): 

    maxlength = 0 
    if not nums: 
        return 0 

    left = 0 
    right = 0 

    while right < len(nums): 
        currSum += nums[right]
        while currSum > k and left <= right: 
            currSum = currSum - nums[left]
            left += 1

        if currSum <= k:
            maxlength = max(maxlength, right-left+1)
        right += 1

    return maxlength 


def maxPointsfromLeftOrRightWithKElements(nums, k): 

    if not nums or k == 0:
        return 0
    if k == 1: 
        return nums[0] if nums[0] >= nums[-1] else nums[-1] 
    
    maxSum = 0 
    
    leftStart = 0 
    leftEnd = k-1 
    rightStart = 0
    
    leftSum = sum(nums[leftStart:leftEnd+1])
    rightSum = 0
    maxSum = max( maxSum, leftSum+ rightSum)
    while leftEnd > 0:
        leftSum = leftSum - nums[leftEnd]
        rightStart -= 1 
        rightSum = rightSum + nums[rightStart]

        currSum = leftSum + rightSum
        maxSum = max(maxSum, currSum)
        
        leftEnd -= 1
        
    return maxSum 

nums = [6, 2, 3,4, 7, 2, 1, 7, 1] 
k = 4
maxPointsfromLeftOrRightWithKElements(nums, k)

s = "cadbzabcd"
#        l
#           r

from collections import defaultdict

def longestSubStringWithoutRepeatingCharacters(s):

    l = 0
    r = 0
    d = defaultdict(int)
    maxLength = 0 

    while r < len(s): 
        if s[r] in d:
            while l <= r and s[l] != s[r]:
                del d[s[l]]
                l += 1
            l += 1

        d[s[r]] = r
        maxLength = max(maxLength, len(d))
        r += 1

    return maxLength

# def longestSubStringWithoutRepeatingCharacters(s):
#     l = 0
#     last_seen = {}
#     maxLength = 0

#     for r, char in enumerate(s):
#         if char in last_seen and last_seen[char] >= l:
#             l = last_seen[char] + 1

#         last_seen[char] = r
#         maxLength = max(maxLength, r - l + 1)

#     return maxLength

nums= [1,1,1,0,0,0,1,1,1,1,0]
k = 2 
def maxConsecutiveOneswithKflipZeros(nums, k):

    if not nums or k <= 0:
        return 0 

    maxLength = 0 
    left = 0 
    count = 0

    for right, val in enumerate(nums):
        if val == 0:
            count += 1 
        while count > k and left <= right:
            if nums[left] == 0:
                count -= 1
            left += 1

        maxLength = max(maxLength, right - left + 1 )
                
    return maxLength

maxConsecutiveOneswithKflipZeros(nums, k)


nums = [3,3,3,1,2,1,1,2,3,3,4]

def fruitSelection(nums, k):

    if not nums or k <= 0:
        return 0 
    
    left = 0 
    d = {} 
    maxlength = 0 
    for right, val in enumerate(nums): 
        d[val] = d.get(val, 0) + 1
        while len(d) > k: 
            key = nums[left]
            d[key] -= 1 
            if d[key] <= 0:
                del d[key]
            left += 1

        maxlength = max(maxlength, right-left+1 )
    return maxlength

k = 2

print(fruitSelection(nums, k))


nums = [1,2, 4] 
def maximumSumOfNonAdjacent(nums): 

    if not nums:
        return 0 
    n = len(nums)
    dp = [-1] * len(nums)
    
    def helper(ind):
        if ind < 0:
            return 0 
        if ind == 0: 
            return nums[0]
        if dp[ind] != -1:
            return dp[ind]
        
        pick = nums[ind] + helper(ind-2)
        notpick = helper(ind-1)
        dp[ind] = max( pick, notpick)
        
        return dp[ind]
    
    return helper(n-1) 

print(maximumSumOfNonAdjacent(nums))

nums = [1, 2, 3, 1]
def houseRobber2(nums):
    n = len(nums)
    if not nums:
        return 0 
    if n <= 3:
        return max(nums)

    @cache
    def helper(i, pickedLastHouse): 
        if i < 0:
            return 0
        if i == 0 and pickedLastHouse:
            return 0
        if i == 0 and not pickedLastHouse:
            return nums[i]
        
        pick = nums[i] + helper(i-2, pickedLastHouse)
        notpick = helper(i-1, pickedLastHouse)
        return max(pick, notpick)
        

    return max(helper(n-1, True), helper(n-2, False) )

grid = [
    [10, 50, 5],
    [5, 100, 7]
    ]


def ninjaTraining(grid):

    days = len(grid)
    tasks = len(grid[0])

    @cache
    def helper(day, lastTask):
        if day == 0: 
            maxi = float("-inf") 
            for task in range(tasks):
                if task == lastTask:
                    continue
                maxi = max( maxi, grid[day][task] )
        else:
            maxi = float("-inf") 
            for task in range(tasks):
                if task == lastTask:
                    continue
                maxi = max( maxi, grid[day][task] + helper(grid[day-1][task]) )
        return maxi 
         


    max( helper(days-1, 3))


def uniquePathsAnother(grid):

    m = len(grid)
    n = len(grid[0])

    @cache
    def helper(r, c):
        if r < 0 or c < 0: 
            return 0 
        if r == 0 and c == 0: 
            return 1

        up = helper(r-1, c)
        left = helper(r, c-1)
        return up + left
    
    return helper(m-1, n-1)

grid = [[0, 0, 0],
        [0, -1, 0],
        [0, 0, 0 ]]

def uniquePaths2(grid):

    m = len(grid)
    n = len(grid[0])

    @cache
    def helper(r, c): 
        if r < 0 or c < 0 or grid[r][c] == -1: 
            return 0 
        if r == 0 and c == 0:
            return 1
        up = helper(r-1, c)
        left = helper(r, c-1)
        return up + left

    return helper(m-1, n-1)

print( uniquePaths2(grid) )


grid = [[10, 8, 2],
        [10, 5, 100],
        [1, 1, 2]
        ]

def minimumPathSum(grid):
    m = len(grid)
    n = len(grid[0])

    @cache 
    def helper(r, c): 
        if r < 0 or c < 0: 
            return float("inf")
        if r == 0 and c == 0: 
            return grid[r][c]

        up = grid[r][c] + helper(r-1, c)
        left= grid[r][c] + helper(r, c-1)

        return min(up, left)

    return helper(m-1, n-1)


prices = [7, 1, 5, 3, 6, 4] 
def bestBuyAndSellStockII(prices): 

    def helper(i, canBuy):
        if i == len(prices)-1: 
            return 0
        
        if canBuy: 
            buy = -prices[i] + helper(1+1, False)
            dontbuy = helper(i+1, True)
            profit = max(buy, dontbuy)
        else:
            sell = prices[i] + helper(i+1, True)
            dontsell = helper(i+1, False)
            profit = max(sell, dontsell)

        return profit
    
    return helper(0, True) 


def bestBuyAndSellStockIII(prices, cap): 

    def helper(i, canBuy, c):
        if c >= cap:
            return 0
        
        if i == len(prices)-1: 
            return 0
        
        if canBuy: 
            buy = -prices[i] + helper(1+1, False, c)
            dontbuy = helper(i+1, True, c)
            profit = max(buy, dontbuy)
        else:
            sell = prices[i] + helper(i+1, True, c+1)
            dontsell = helper(i+1, False, c)
            profit = max(sell, dontsell)

        return profit
    
    return helper(0, True, 0) 


def longestCommonSubSequence(s1, s2): 

    m = len(s1) 
    n = len(s2)

    def helper(i, j): 
        if i < 0 or j < 0:
            return 0 
        if s1[i] == s2[j]: 
            return 1 + helper(i-1, j-1)
        else:
            return max( helper(i, j-1), helper(i-1, j) )

    return helper(m-1, n-1)


def countPalindromicSubSring(s): 

    # Approach 1
    # We can create substrings of variou lengths from all starting positions
    # Then check if its a Palindrome, Time compleity will be O(n)2 for creating O(n) for checking 
    count =  0

    for i in range(len(s)): 
       for j in range(i+1, len(s)+1):
            word = s[i:j]
            if word == word[::-1]:
                print(word)
                count+=1 
    return count

print( countPalindromicSubSring("abba")) 


def countPalindromicSubString2(s): 

    count = 0
    t = [ [-1 for _ in range(len(s))] for _ in range(len(s)) ]
    print(t)

    def check(i,j): 
        if i > j: 
            return True
        if t[i][j] != -1: 
            return t[i][j]
        if s[i] == s[j]: 
            t[i][j] = check(i+1, j-1)
            return t[i][j]
        t[i][j] = 0 
        return t[i][j] 
        

    for i in range(len(s)):
        for j in range(i, len(s)):
            if(check(i, j)):            
                count+=1 
    print(t)
    return count


print(countPalindromicSubString2("abba"))


def countPalindromincSubString3(s):
    n = len(s) 
    t = [[False for _ in range(n)] for _ in range(n)]
    count= 0
    for length in range(1, n+1):
        for i in range(len(s) - length + 1):
            j = i + length - 1

            if length <= 2: 
                t[i][j] = s[i]==s[j] 
            else:
                t[i][j] = (s[i] == s[j] and t[i+1][j-1])
            if t[i][j] == 1:
                count +=1 

    return count


print(countPalindromincSubString3("abba"))        


def countPalindromicSubString4(s): 

    count = [0] 
    def check(i, j):
        while i >= 0 and j < len(s) and s[i] == s[j]: 
            count[0] += 1 
            i -= 1
            j += 1
 

    for i in range(0, len(s)): 
        check(i, i)
        check(i, i+1)

    return count[0]

print( countPalindromicSubString4("abba"))