from collections import deque
from collections import defaultdict
from collections import Counter
import heapq

#best time to Buy and Sell Stock ( only once )
def maxProfit(prices):
    maxp = 0 
    minv = float("inf")
    for i, v in enumerate(prices):
        if v < minv:
            minv = v
        else:
            maxp = max( maxp, prices[i]-minv)
    return maxp 

print(maxProfit([7,1,5,3,6,4]))
print(maxProfit([7,6,4,3,1]))

#Best Time to Buy and Sell Stock 2 - Buy and Sell any number of times
def maxProfit2(prices):
    #         [7, 1, 5, 2, 3, 6, 4]
    #maxProfit[0, 0, 4, 4, 5, 8, 8]

    maxProfitSoFar = [0]*len(prices)
    for i in range(1,len(prices)):
        if prices[i] < prices[i-1]:
            maxProfitSoFar[i] = maxProfitSoFar[i-1]
        else:
            maxProfitSoFar[i] = (prices[i] - prices[i-1]) + (maxProfitSoFar[i-1])

    return maxProfitSoFar[-1]


#number of ways to climb n steps
def climbStairs(n):
    numways = [0]*(n+1)
    numways[0] = 1 
    numways[1] = 1
    for i in range(2,len(numways)):
        numways[i] = numways[i-1]+numways[i-2]
    return numways[-1]

print(climbStairs(5))
print(climbStairs(7))
print(climbStairs(4))

# maximum Product of 3 numbers
def maximumProduct(nums):
    nums.sort(reverse=True)
    return nums[0]*max( (nums[1]*nums[2]), (nums[-1]*nums[-2]))

print("maximumProduct = ")
print( maximumProduct([1,2,3,4,-5,-6]))

# Maximum Subarray 
def maxSubArray(nums):
    if not nums:
        return 0 
    currSum = maxSum = nums[0]
    for num in nums[1:]:
        currSum = max(num, currSum + num)
        maxSum = max(currSum, maxSum)
    return maxSum 


#Two Sum 
def twoSum(nums, target):
    d = defaultdict(int)
    for i, v in enumerate(nums):
        remaining = target - v
        if remaining not in d:
            d[v] = i
        else:
            return [d[remaining], i]
    
# needle in hayStack 
def strstr(haystack, needle):
    l = len(needle)
    if not l:
        return 0
    res = -1
    i = 0 
    while i <= (len(haystack)-len(needle)):
        if haystack[i] == needle[0]:
            j = 1
            while j < len(needle):
                if haystack[i+j] != needle[j]:
                    break
                j+=1
            if j == len(needle):
                return i
        i+=1    
    return res

print("found needle at ", strstr("hello", "ll"))

# count how many palindromic substrings in this string.
# combination approach .. doesnt work because combination [0,3] is not valid

def palindromicSubString2(s):
    
    def createCombinations(s):
        arr = []
        def combination(temp, j, depth):
            if len(temp) == depth:
                if temp not in arr:
                    print(temp)
                    temp2=[]
                    for i in temp:
                        temp2.append(s[i])
                    arr.append(temp2)
            else:
                for i in range(j, len(s)):
                    combination(temp+[i], i+1, depth)

        for d in range(1,len(s)+1):
            for i, l in enumerate(s):
                combination([i], i+1, d)

        return arr

    def isPalindrome(word):
        return word == word[::-1]

    combinations = createCombinations(s)
    print(combinations)
    count = 0
    for i in combinations:
        if isPalindrome(i):
            count+=1 
    return count 

print(palindromicSubString2("aaa"))


# count how many palindromic substrings in this string. 
# DP approach
 
def palindromicSubString(s):
    count = 0
    n = len(s)
    dp = [ [i==j for j in range(n) ] for i in range(n)]
    print(dp)
    for d in range(1, n):
        for i in range(0, n-d):
            j = i+d
            if s[i] == s[j]:
                dp[i][j] = (j-i)==1 or dp[i+1][j-1]
    print(dp)
    for i in range(n):
        for j in range(i,n):
            if dp[i][j]:
                count+=1 
    return count

palindromicSubString("abbac")


# maximium events you can attend
def maxEvents(events):
    sortkey = lambda e:(e[1],e[0])
    events.sort(key=sortkey)
    print(events)
    maxevents = 0 
    days = set()
    for event in events:
        for eventday in range(event[0], event[1]+1):
            if eventday not in days:
                days.add(eventday)
                maxevents+=1 
                break

    print(events)
    print(days)
    return maxevents

print(maxEvents([[1,4],[4,4],[2,2],[3,4],[1,1]]))
print(maxEvents([[1,1],[1,2],[1,3],[1,4],[1,5],[1,6],[1,7]]))
print(maxEvents([[1,2],[2,3],[3,4],[1,2]]))

from operator import *
print(sub(5,3))
print(mul(5,3))
print(add(5,3))

def diffWaysToCompute(input):
    ops = {"+": add, 
           "-": sub,
           "*": mul}
    ans = []
    for i, c in enumerate(input):
        if c in ops:
            left = diffWaysToCompute(input[:i])
            right = diffWaysToCompute(input[i+1:])
            ans.extend([ops[c](a,b) for a in left for b in right])
    return ans if ans else [int(input)]

print(diffWaysToCompute("2*3-4*5"))


a = "abc"
b = "bbc"

c1 = Counter(a)
c2 = Counter(b)
print(c1)
print(c2)
print(c1-c2)
print((c1-c2)[0])

word = "ba"
for i in range(len(word)):
    print(word[:i]+word[i+1:])


# longest string Chains
def longestStrChain(words):
    words.sort(key=len)
    answer = 1
    d = {}
    for word in words:
        for i in range(len(word)):
            sub = word[:i] + word[i+1:]
            if sub in d:
                d[word] = d[sub]+1
                answer = max(answer, d[word])
        if word not in d:
            d[word] = 1
    
    return answer

class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None 


def createTree(root, i, n, arr):
    if i < n:
        if arr[i] != None:
            root = TreeNode(arr[i])
            root.left = createTree(root.left, 2*i+1, n, arr)
            root.right = createTree(root.right, 2*i+2, n, arr)
    return root
    
arr = [1,2,3,None, 5, None, 4]
root = None
i = 0 
n = len(arr)
root = createTree(root, i, n, arr)


def createRightSideView(root):
    res = []
    if not root:
        return res
    d = deque()
    d.append(root)
    while d:
        l = len(d)
        p = []
        for i in range(l):
            node = d.popleft()
            p.append(node.val)
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
        print(p)
        while p[-1] == None:
            p.pop()
        res.append(p[-1])
    print(res)

createRightSideView(root)

# Maximum Length of Repeated Subarray 
# Dynamic Programing
def findLength(A, B):
    lenA = len(A)+1
    lenB = len(B)+1
    dp = [[0 for i in range(lenB)] for j in range(lenA)]
    # print(dp)
    maxlen = 0 
    for i in range(1,lenA):
        for j in range(1,lenB):
            if A[i-1] == B[j-1]:
                dp[i][j] = dp[i-1][j-1]+1
                maxlen = max(maxlen, dp[i][j])
    # print(dp)
    return maxlen 

A = [1,2,3,2,1]
B = [3,2,1,4,7]
print(findLength(A,B))

def constructTreeFromPostOrderAndInOrder(postOrder, inOrder):
    
    def getSubTreePostOrder(postOrder, subTreeInorder):
        subTreePostOrder = []
        for i in range(len(postOrder)-1, -1, -1):
            if postOrder[i] in subTreeInorder:
                subTreePostOrder.append(postOrder[i])
        return list(reversed(subTreePostOrder))
        
    if not len(postOrder):
        return None
    rootval = postOrder[-1]
    root = Node(rootval)
    idx = inOrder.index(rootval)

    leftSubTreeInorder = inOrder[:idx]
    leftSubTreePostOrder = getSubTreePostOrder(postOrder, leftSubTreeInorder)
    leftchild = constructTreeFromPostOrderAndInOrder(leftSubTreePostOrder, leftSubTreeInorder)
    if leftchild:
        root.left = leftchild 

    rightSubTreeInOrder = inOrder[idx+1:]
    rightSubTreePostOrder = getSubTreePostOrder(postOrder, rightSubTreeInOrder)
    rightchild = constructTreeFromPostOrderAndInOrder(rightSubTreePostOrder, rightSubTreeInOrder)
    if rightchild:
        root.right = rightchild

    return root

def constructTreeFromPreOrderAndInOrder(preOrder, inOrder):
    
    def getSubTreePreOrder(preOrder, subTreeInorder):
        subTreePreOrder = []
        for i in preOrder:
            if i in subTreeInorder:
                subTreePreOrder.append(i)
        return subTreePreOrder

    if not len(inOrder) or not len(preOrder):
        return None
    
    rootval = preOrder[0]
    root = TreeNode(rootval)
    idx = inOrder.index(rootval)
    
    #lets create root->left
    leftSubTreeInorder = inOrder[:idx]
    leftSubTreePreorder = getSubTreePreOrder(preOrder, leftSubTreeInorder)
    leftchild = constructTreeFromPreOrderAndInOrder(leftSubTreePreorder, leftSubTreeInorder)
    if leftchild:
        root.left = leftchild

    #lets create root->right
    rightSubTreeInorder = inOrder[idx+1:]
    rightSubTreePreorder = getSubTreePreOrder(preOrder, rightSubTreeInorder)
    rightchild = constructTreeFromPreOrderAndInOrder(rightSubTreePreorder, rightSubTreeInorder)
    if rightchild:
        root.right = rightchild

    return root 

def levelorderTraversal(root):
    res = []
    if not root:
        return res
    d = deque()
    d.append(root)
    while d:
        l = len(d)
        p = []
        for i in range(l):
            node = d.popleft()
            p.append(node.val)
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
        print(p)

preOrder = [3,9,20,15,7]
inOrder  = [9,3,15,20,7]

root = constructTreeFromPreOrderAndInOrder(preOrder, inOrder)
levelorderTraversal(root)

def numberOfIslands(grid):
    rows = len(grid)
    cols = len(grid[0])
    visited = [[0 for c in range(cols)] for r in range(rows)]
    
    def dfs(r,c):
        dr = [1,-1, 0, 0]
        dc = [0, 0, 1, -1]
       
        for i in range(len(dr)):
            rr = r + dr[i]
            cc = c + dc[i]
            if rr < 0 or rr >= rows or cc < 0 or cc >= cols:
                continue
            if visited[rr][cc]:
                continue
            if grid[rr][cc] == "0":
                continue
            visited[rr][cc] = 1
            dfs(rr,cc)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if not visited[r][c] and int(grid[r][c]):
                dfs(r,c)
                count+=1
    
    return count

grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
print(numberOfIslands(grid))

def minMeetingRooms(intervals):

    myFunc = lambda x: x[0]
    intervals.sort(key=myFunc)
    free_rooms = [] 
    heapq.heappush(free_rooms, intervals[0][1])

    for i in intervals[1:]:
        if free_rooms[0] <= i[0]:
            heapq.heappop(free_rooms)
        heapq.heappush(free_rooms, i[1])

    return len(free_rooms)

#knight moves
def count_sequences(start_position, num_hops):
    cache = {}
    NEIGHBORS_MAP = {
    1: (6, 8),
    2: (7, 9),
    3: (4, 8),
    4: (3, 9, 0),
    5: tuple(),  # 5 has no neighbors
    6: (1, 7, 0),
    7: (2, 6),
    8: (1, 3),
    9: (2, 4),
    0: (4, 6),
}
    def neighbors(position):
        return NEIGHBORS_MAP[position]
    def helper(position, num_hops):
        if (position, num_hops) in cache:
            return cache[ (position, num_hops) ]

        if num_hops == 0:
            return 1
        else:
            num_sequences = 0
            for neighbor in neighbors(position):
                num_sequences += helper(neighbor, num_hops - 1)
            cache[ (position, num_hops) ] = num_sequences
            return num_sequences

    res = helper(start_position, num_hops)
    return res

def searchMatrix(matrix, target):
    rows = len(matrix)
    cols = len(matrix[0])

    # edge cases for faster returns 
    if matrix[0][0] > target:
        return False
    if matrix[rows-1][cols-1] < target:
        return False
    row = len(matrix)-1 
    col = 0 

    while row >= 0 and col < cols:
        if matrix[row][col] > target:
            row-=1
        elif matrix[row][col] < target:
            col+=1 
        else:
            return True
    return False

def inorderSuccessor(root, p):
    stack = [None, None]

    def inOrder(root, p): 
        if not root:
            return None
        inOrder(root.left, p)
        print(root.val)
        if stack[0] != None and stack[1] == None:
            stack[1] = root.val
        if root.val == p:
            stack[0] = p
        inOrder(root.right, p)
    inOrder(root, p)

    return stack[1]

arr = [2,1,3]
root = None
i = 0 
n = len(arr)
root = createTree(root, i, n, arr)
print("InOrder Successor !! ")
print(inorderSuccessor(root, 1))

def maximalSquare(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    maxsquare = 0
    dp = [[0 for c in range(cols+1)] for r in range(rows+1)]
    for r in range(1, rows+1):
        for c in range(1, cols+1):
            if matrix[r-1][c-1] == 1:
                dp[r][c] = min(dp[r-1][c], dp[r-1][c-1], dp[r][c-1])+1
                maxsquare = max(maxsquare, dp[r][c])
    print(maxsquare)
    return maxsquare*maxsquare
matrix = [[0, 1, 1, 1, 0],
          [1, 1, 1, 1, 1],
          [0, 1, 1, 1, 1],
          [0, 1, 1, 1, 1],
          [0, 0, 1, 1, 1]
          ]
print(maximalSquare(matrix))

def findItinerary(tickets):
    # print(tickets)
    d = defaultdict(list)
    din = defaultdict(int)
    dout = defaultdict(int)
    path = []

    for src, dest in tickets:
        d[src].append(dest)
        d[src].sort(reverse=True)
        if dest not in d:
            d[dest] = []
        dout[src] += 1
        if dest not in dout:
            dout[dest]=0
        din[dest] += 1
        if src not in din:
            din[src]=0 
    # print(d)
    # print(din)
    # print(dout)

    for i in din:
        if (din[i]-dout[i] > 1) or (dout[i]-din[i] > 1):
            # print(" No Eulierian path exists")
            return path
    # print("There exsists one Eulierian path..lets find it")

    def dfs_helper(airport):
        while dout[airport] != 0:
            dout[airport] -= 1
            next_airport = d[airport].pop()
            dfs_helper(next_airport)
        path.append(airport)

    dfs_helper("JFK")    
    return path[::-1]

def ThreeSum(nums):
    ans = []
    def combinations(combination, j, depth):
        if len(combination) == depth:
            if sum(combination) == 0:
                if sorted(combination) not in ans:
                    ans.append(sorted(combination))
        else:
            for i in range(j, len(nums)):
                combinations(combination+[nums[i]],i+1, depth )
    for i in nums:
        combinations([],0, 3)
    print(ans)

ThreeSum([-1, 0, 1, 2, -1, -4])

def TrappingRainWater(heights):
    # height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    maxleftwall = 0
    leftwall = [0] * (len(height))
    rightwall =[0] * (len(height))

    j = len(height)-1
    while j >= 0:
        rightwall[j-1] = max(height[j], rightwall[j])
        j = j-1

    rightwall[len(height)-1] = 0
    sum = 0

    for i in range(1, len(height)):
        leftwall[i] = max(leftwall[i-1], height[i-1])
        capacity = min( rightwall[i], leftwall[i] ) - height[i] 
        if capacity > 0:
            sum = sum + capacity

    # print(leftwall)
    # print(height)
    # print(rightwall)

    print(sum)

height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
TrappingRainWater(height)

scores= [100,90,90,80,75,60]
alice = [50,65,77,90,102]

def climbingLeadgerboard(scores, alice):
    ranks = [1]*len(scores)
    maxscore = scores[0]
    for i in range(1, len(ranks)):
        if scores[i] == scores[i-1]:
            ranks[i] = ranks[i-1]
        else:
            ranks[i] += ranks[i-1]

    print(scores)
    print(ranks)
    aliceranks = []
    for ascore in alice:
        while len(scores) and ascore > scores[-1]:
            scores.pop()
            ranks.pop()
        if not len(scores):
            aliceranks.append(1)
        elif ascore == scores[-1]:
            aliceranks.append(ranks[-1])
        else:
            aliceranks.append(ranks[-1]+1)
    print(aliceranks)
        
climbingLeadgerboard(scores, alice)



class movingAverage(object):
    def __init__(self, count):
        self.count = count  
        self.dq = deque()
        self.sum = 0 

    def next(self, num): 
        if len(self.dq) == self.count:
            self.sum -= self.dq.popleft()
        
        self.dq.append(num)    
        self.sum += num 
        return self.sum/len(self.dq) 


def longestPalindromicSubString(s): 
    n = len(s)
    if n == 1: 
        return 1
    if n == 2: 
        if s[0] != s[1]: 
            return 1
        else:
            return 2 
    maxlength = 0

    def check(i, j): 
        while i >=0 and j < n and s[i] == s[j]: 
            maxlength = max( maxlength, j-i+1)
            i -= 1 
            j += 1 

    for i in range(0, n): 
        check(i, i)
        check(i, i+1)

    return maxlength


def nextPermutation(nums): 

    if not len(nums) or len(nums)== 1:
        return nums 
    
    # first find the dip 
    # if dip is not found until index 0 then return nums[::-1]
    i = len(nums)-1 
    j = i-1
    while j >=0 and nums[j] >= nums[i]:
        j-=1
        i-=1 
    if j < 0:
        return nums[::-1] 
    else:
        index = j 

    swapIndex = None
    swapNum = float("inf")
    for i in nums[j+1:]:
        if nums[i] > nums[index] and nums[i] < swapNum:
            swapNum = nums[i]
            swapIndex = i

    nums[index], nums[swapIndex]  = nums[swapIndex], nums[index]

    leftNums = nums[:index+1]
    rightNums = sorted(nums[index+1:])

    nums = leftNums+rightNums
    print(nums)


def allPermutation(nums): 

    seen = set() 
    result = [] 

    def recurs(ds, seen): 
        if len(ds) == len(nums): 
            result.append([nums[i] for i in ds])
            return 
        else: 
            for i in range(len(nums)): 
                if i not in seen: 
                    seen.add(i)
                    ds.append(i)
                    recurs(ds, seen)
                    seen.remove(i)
                    ds.pop()

    recurs([], seen)
    print( result)

allPermutation(['A','B','C'])




               