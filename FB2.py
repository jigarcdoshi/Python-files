from collections import Counter, defaultdict
import collections
from collections import deque
from functools import wraps
import math
import sys


def ArraySizeToHalf(arr):
    c = sorted(collections.Counter(arr).values(), reverse=True)
    total_count = 0
    half = len(arr)/2
    for index, count in enumerate(c):
        total_count += count
        if total_count >= half:
            return index+1
    return 0

class Node(object):
    def __init__(self, val=0, left=None, right=None):
        self.left = left
        self.right = right
        self.val = val

def createTree(root, i, n, arr):
    if i < n:
        if arr[i] != None:
            root = Node(arr[i])
            root.left = createTree(root.left, 2*i+1, n, arr)
            root.right = createTree(root.right, 2*i+2, n, arr)
    return root

def InOrderTraversal(root): #left, root, right
    if not root:
        return 
    InOrderTraversal(root.left)
    print(root.val, end = " ")
    InOrderTraversal(root.right)

def PreOrderTraversal(root): #root, left, right
    if not root:
        return
    print(root.val, end=" ")
    PreOrderTraversal(root.left)
    PreOrderTraversal(root.right)

def PostOrderTraversal(root):#left, right, root
    if not root:
        return None
    PostOrderTraversal(root.left)
    PostOrderTraversal(root.right)
    print(root.val, end=" ")

def iterativeInOrderTraversal(root): #left, root, right
    if not root:
        return
    s = []
    while True:
        if root:
            s.append(root)
            root = root.left
        else:
            if not len(s):
                break
            root = s.pop()
            print(root.val, end =" ")
            root = root.right

def iterativePreOrderTravsersal(root): #root, left, right
    if not root:
        return
    s = [root]
    # val = [root.val]
    while len(s):
        root = s.pop()
        print(root.val, end=" ")
        if root.right:
            s.append(root.right)
        if root.left:
            s.append(root.left)

def iterativePostOrderTraversal(root): #left, right, root
    if not root:
        return
    s1 = [root]
    s2 = []
    while len(s1):
        root = s1.pop()
        s2.append(root)
        if root.left:
            s1.append(root.left)
        if root.right:
            s1.append(root.right)
    while len(s2):
        root = s2.pop()
        print(root.val, end=" ")

def levelOrderTraversal(root):
    if not root:
        return None
    d = collections.deque()
    d.append(root)
    output = []
    while len(d):
        p = []
        for i in range(len(d)):
            node = d.popleft()
            p.append(node.val)
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
        output.append(p)
    output.reverse()
    return output

def findleaves(root):
    if not root:
        return 
    s = []
    output = []
    top = root
    def is_leaf(root):
        return (root.left == None and root.right == None)

    def posttraversal(top, root, s, left_child):
        if is_leaf(root):
            s.append(root.val)
            if left_child:
                top.left = None
            else:
                top.right = None
            return
        if root.left:
            posttraversal(root, root.left, s, True)
        if root.right:
            posttraversal(root, root.right, s, False)
    
    while not is_leaf(root):   
        posttraversal(top, root, s, True)
        output.append(s)
        s = []

    output.append([root.val])
    print(output)

def height_of_tree(root):
    if not root:
        return -1
    return 1+max(height_of_tree(root.left), height_of_tree(root.right))

def find_leaves_another_approach(root):
    if not root:
        return None
    d = defaultdict(list)

    def getheight(root):
        if not root:
            return -1
        left = getheight(root.left)
        right = getheight(root.right)
        currheight = max(left,right)+1
        d[currheight].append(root.val)
        return currheight
    
    getheight(root)
    # print(d)
    p =  [values for values in d.values()]
    # print(p)
    return p


def grayCode(n):
    binarray = [ (bin(i).split('b'))[1].zfill(n) for i in range(0, pow(2,n))]
    print(binarray)
    def isOneCharDiff(str1, str2):
        diff = 0 
        for i in range(len(str1)):
            if str1[i]!=str2[i]:
                diff +=1 
            if diff >1:
                return False
        return True

    for i in range(len(binarray)):
        j = i+1
        while j < len(binarray) and not isOneCharDiff(binarray[i], binarray[j]):
            j=j+1
        binarray[i+1], binarray[j] = binarray[j], binarray[i+1]
        print(binarray)


def mergeIntervals(intervals):
    d = collections.deque()
    intervals = sorted(intervals)
    for i in intervals:
        d.append(i)
    output = []
    while len(d)>1:
        firstInterval = d.popleft()
        secondInterval = d.popleft()
        if secondInterval[0] <= firstInterval[1]: #there is an overlap
            mergedInterval= [min(firstInterval[0],secondInterval[0]), max(firstInterval[1],secondInterval[1])]
            d.appendleft(mergedInterval)
        else:
            output.append(firstInterval)
            d.appendleft(secondInterval)
    
    while len(d):
        output.append(d.popleft())
    # print(output)
    return output


def addBinary(a, b):
    output = collections.deque()
    if len(a) > len(b):
        b = b.zfill(len(a))
    else:
        a = a.zfill(len(b))
    carry = 0
    for i in range(len(a)-1,-1,-1):
        if (carry == 0 and (a[i] == "0" or b[i]=="0")):
            carry = 0
            if (a[i]=="0" and b[i]=="0"):
                output.appendleft("0")
            else:
                output.appendleft("1")
        if carry == 1 and (a[i] == '0' and b[i] == '0'):
            carry = 0
            output.appendleft("1")

        if (a[i] == "1" and b[i] == "1"):
            if carry == 0:
                output.appendleft("0")
            else:
                output.appendleft("1")
            carry = 1
        else:
            if carry == 1 and (a[i] == "1" or b[i] == "1"):
                output.appendleft("0")
                carry = 1
    if carry:
        output.appendleft(str(carry))
    l = ''.join(list(output))
    return l

print(addBinary("1010", "1011"))


def diameterOfTree(root):
    if not root:
        return 0
    def heightOfTree(node):
        if not node:
            return -1
        return 1+max(heightOfTree(node.left), heightOfTree(node.right))
    
    lheight = heightOfTree(root.left)
    rheight = heightOfTree(root.right)

    ldiameter = diameterOfTree(root.left)
    rdiameter = diameterOfTree(root.right)

    return max((1+lheight+rheight), ldiameter, rdiameter)


def validPalindrome(s):
    #corner case returns
    l = 0
    r = len(s)-1
    while l<=r:
        if s[l] != s[r]:
            s1 = s[l:r]
            s2 = s[l+1:r+1]
            return (s1 == s1[::-1] or s2 == s2[::-1])
        l+=1 
        r-=1
    return True


def rangeSumBST(root, low, high):
    if not root: 
        return 0
    result = [] 
    def inOrderTraversal(node):
        if not node:
            return
        if node.val >= low:
            inOrderTraversal(node.left)
        if low <= node.val <= high:
            result.append(node.val)
        if node.val <= high:
            inOrderTraversal(node.right)
    
    inOrderTraversal(root)
    print(result)
    return sum(result)

def isAlienSorted(words, order):
    if len(words) <=1:
        return True
    order = ['0']+ list(order)
    
    def compare(word1, word2, order):
        l1 = len(word1)
        l2 = len(word2)
        if (l2 < l1):
            word2 = word2+('0'*(l1-l2))

        for i in range(min(len(word1), len(word2))):
            if order.index(word1[i]) < order.index(word2[i]):
                return True
            if order.idex(word1[i]) > order.index(word2[i]):
                return False
        return True

    for i in range(len(words)-1):
        if not compare(words[i], words[i+1], order):
            return False
    return True

order = "hlabcdefgijkmnopqrstuvwxyz"
words = ["hello","leetcode"]


print(isAlienSorted(words, order))


# Kth Missing Positive Number

def findKthPositive(arr, k):
    for i in range(1, arr[-1]+k+1):
        if i not in arr:
            k-=1
        if k == 0:
            return i
        

print(findKthPositive(arr = [2,3,4,7,11], k = 5))
print(findKthPositive(arr = [1,2], k = 1))


def closestValue(root, target):
    if not root: 
        return
    pred = [None]
    post = [None]
    def dfs(root):
        if not root or (pred[0] and post[0]):
            return
        dfs(root.left)
        if(root.val <= target):
            if not pred[0] or (abs(pred[0]-target) > abs(target-root.val)):
                pred[0] = root.val
        else:
            if not post[0] or (abs(post[0]-target) > abs(target-root.val)):
                post[0] = root.val
        dfs(root.right)
    
    dfs(root)
    if pred[0] == None:
        return post[0]
    elif post[0] == None:
        return pred[0]
    else:
        if abs(target-pred[0]) <= abs(target-post[0]):
            return pred[0]
        else:
            return post[0]

def divide(dividend, divisor):
    #check for 0s in dividend and divisor 
    if dividend == 0:
        return 0
    # positive numbers are less than negative.For every positive int 
    # there is a negative int. But not the other way around. hence it is 
    # better to convert both numbers to negative to avoid overflow. 
    quotient = 0
    negatives = 2 
    if divisor > 0:
        divisor = -divisor
        negatives -= 1
    if dividend > 0:
        dividend = -dividend
        negatives -= 1

    # brute force approach is to keep substracting divisor from dividend but 
    # for a long dividend and small divisor it will be very time consuming.
    # So we will use some optimizing technique to keep doubling divisor until 
    # divisor > dividend
    powerOfTwo = 1
    while dividend <= (divisor << 1):
        divisor = divisor << 1
        print(divisor)
        powerOfTwo = powerOfTwo << 1

    print(powerOfTwo)
    
    while powerOfTwo >= 1 and dividend < 0:
        if dividend - divisor <= 0:
            dividend -= divisor
            quotient += powerOfTwo
        divisor = divisor >> 1
        powerOfTwo = powerOfTwo >> 1

    return quotient if negatives != 1 else -quotient

divide(93706,157)
divide(-7, 3)
divide(0, 1)
divide(1, 1)

# def wordBreak(s, wordDict):
#     def recur(s, wordDict, start):
#         if start == len(s):
#             return True
#         for end in range(start+1, len(s)+1):
#             if s[start:end] in wordDict and recur(s, wordDict, end):
#                 return True
#         return False

#     return recur(s, wordDict, 0)

def wordBreak(s, wordDict):
    def helper(s, wordDict, memo):
        if not len(s):
            return True
        for word in wordDict:
            if word == s[0:len(word)] and helper(s[len(word):], wordDict, memo):
                memo[s] = True
                return True
        memo[s] = False
        return False
    memo = {}
    return helper(s, wordDict, memo)

print(wordBreak("catsandog", ["cats","dog","sand","and","cat"]))

def wordBreakDP(s, wordDict):
    dp = [False]*(len(s)+1)
    dp[0] = True
    for i in range(0,len(s)+1):
        for j in range(i-1, -1, -1):
            if dp[j] and s[j:i] in wordDict:
                dp[i] = True
                break
    return dp[len(s)]

print(wordBreakDP(s = 'abcdef', wordDict = ["ab","cd","ef"]))


def reverseString(s):
    result = (s.split())
    result.reverse()
    result = (" ").join(result)
    print(result)

# import timeit
def checkSubArraySum(nums, k): #bool
    L = len(nums)
    dp = [[0 for _ in range(L)] for _ in range(L)]

    for i in range(L):
        for j in range(i, L):
            if i == j:
                dp[i][j] = nums[j]
                print(dp[i][j], end = " ")
            else:
                dp[i][j] = nums[j] + dp[i][j-1]
                print(dp[i][j], end = " ")
                if dp[i][j] % k == 0:
                    return True
        print("\n")
    return False

class Solution(object):
    s = None
    def reverse(self, word, l, r):
        while l<=r:
            word[l], word[r] = word[r], word[l]
            l+=1
            r-=1

    def reverseWords(self, s):
        self.s = s
        self.reverse(self.s, 0, len(s)-1)
        beg = 0 
        for idx, char in enumerate(self.s):
            if char == " ":
                self.reverse(self.s, beg, idx-1)
                beg = idx+1
            if idx==len(self.s)-1:
                self.reverse(self.s, beg, idx)
        print(self.s)

sol = Solution()
sol.reverseWords( ["t","h","e"," ","s","k","y"," ","i","s"," ","b","l","u","e"])



# def numDecoding(s):
#     d = defaultdict(int)
#     for i in range(1,27):
#         d[str(i)]+=1
#     count= [0] 
#     def helper(s):
#         if (len(s) == 1 or len(s) == 2) and s in d:
#             return True
#         elif len(s)>2:
#             for i,c in enumerate(s):
#                 if (helper(s[:i+1]) and helper(s[i+1:])):
#                     return True
#         return False

#     for i,c in enumerate(s):
#         if (helper(s[:i+1]) and helper(s[i+1:])):
#             count[0]+=1
#             print(s[:i+1], s[i+1:])

#     return count[0]


def numDecoding(s):
    dp = [0]*len(s)
    if s[0]=='0':
        return 0 
    dp[0] = 1
    for i in range(1, len(dp)):
        temp = 0
        if s[i]=="0":
            if int(s[i-1:i+1]) > 26:
                temp = -1
            else:
                temp = 0
        else: 
            if int(s[i-1:i+1]) < 27:
                temp = 1
        dp[i] = dp[i-1]+temp
    
    return(dp[-1])


def twoSum(target, nums, ans ):
    d = defaultdict(int)
    for i, v in enumerate(nums):
        if target-v in d:
            ans.add(target, target-v, v)
        d[v]=i

def threeSum(nums, k):
    nums.sort()
    ans = set()
    for i, v in enumerate(nums):
        twoSum(-v, nums[i+1:], ans)
    return ans



def validateBST(root):

    if not root:
        return True
    
    def preOrderTraversal(node, min, max ):
        if not node:
            return True
        if ( node.val < min ) or ( node.val > max ):
            return False
        l = preOrderTraversal(node.left, min, node.val)
        r = preOrderTraversal(node.right, node.val, max)
        return  (min <= node.val <= max) and l and r

    return preOrderTraversal(root, float("-inf"), float("inf"))

#TODO
def longestPalindrome(s):
    if not s:
        return 0

    dp = [[i==j for i in range(len(s))] for j in range(len(s)) ]
    result = 1
    res = s[0]
    
    for k in range(1, len(dp)-1):
        i = 0
        j=k
        while i < len(dp)-1:
            if s[i] == s[j] and dp[i+1][j-1]:
                dp[i][j] = True
                if j-i+1 >=result:
                    res=s[i:j+1]
                    result = j-i+1
            i+=1
            j+=1
    return res

def myPow(x, n):
    
    if n < 0:
        x = 1/x
    n = abs(n)
    pow = 1
    while n:
        if n % 2 == 1:
            pow=pow*x
        x=x*x
        n=n//2

    return pow     

def longestSubstringWithoutRepeatingCharacters(s):
    l = 0
    r = 0 
    maxlen = 0
    d = defaultdict(int)
    for r in range(len(s)):
        while s[r] in d:
            d.pop(s[l])
            l+=1
        d[s[r]] = r
        maxlen = max(maxlen, len(d))
    return maxlen

def checkValidString(s):
    L = len(s)
    bracketStack = []
    starStack = []
    for i, c in enumerate(s):
        if c == "(":
            bracketStack.append(i)
        if c == "*":
            starStack.append(i)
        if c == ")":
            if len(bracketStack):
                bracketStack.pop()
            elif len(starStack):
                starStack.pop()
            else:
                return False
    
    while len(bracketStack):
        if not len(starStack):
            return False
        if bracketStack.pop() > starStack.pop():
            return False
    return True



class ListNode(object):
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def createLinkedList(arr):
    head = None
    for i in arr:
        if head==None:
            head = ListNode(i)
        else:
            curr = head 
            while curr.next:
                curr=curr.next
            curr.next = ListNode(i)
    return head 

def printList(head):
    if not head:
        return
    curr = head 
    while curr.next:
        print(curr.val, end="->")
        curr = curr.next
    print(curr.val)


def insert(head, insertVal):
    if not head:
        head = ListNode(insertVal)
        return head
    temp = ListNode(insertVal)
    if head.next == head:
        head.next = temp
        temp.next = head
        return head 

    curr = head
    next = curr.next
    while True:
        if (curr.val <= insertVal <= next.val) or (curr.val > next.val and  insertVal > curr.val):
            curr.next = temp
            temp.next = next
            break
        curr=curr.next 
        next = next.next
    return head 

def maxSubArrayProduct(nums):
    dpMax = [0]*len(nums)
    dpMin = [0]*len(nums)
    dpMax[0] = dpMin[0] = nums[0]
    currMax = nums[0]
    for i in range(1,len(nums)):
        v = nums[i] 
        dpMax[i] = max( dpMax[i-1]*v, dpMin[i-1]*v, v) 
        dpMin[i] = min( dpMax[i-1]*v, dpMin[i-1]*v, v)
        currMax = max(currMax, dpMax[i])

    return currMax

def isOneDistance(s, t):
    oneStep = False
    if len(s) == len(t):
        for i in range(len(s)):
            if s[i] == t[i]:
                continue
            elif s[i] != t[i]:
                if not oneStep:
                    oneStep = True
                    continue
                else:
                    return False
        if not oneStep:
            return False
    
    if len(s) > len(t):
        biggerString = s
        smallerString = t
    else:
        biggerString = t
        smallerString = s
    for i in range(len(biggerString)):
        temp = biggerString[:i]+biggerString[i+1:]
        if temp == smallerString:
            return True
    return False
 
def searchInRotatedArrayII(nums, target):
    l = 0 
    r = len(nums)-1 
    while l <= r:
        mid = (l+r)//2
        if nums[mid] == target:
            return True
        if nums[mid] == nums[l] and nums[mid] == nums[r]:
            l=l+1
            r=r-1
        else: 
            if nums[l] <= nums[mid]:
                if nums[l] <= target <= nums[mid]:
                    r=mid-1
                else:
                    l=mid+1
            else:
                if nums[mid] <= target <= nums[r]:
                    l=mid+1
                else:
                    r=mid-1
    return False

print(searchInRotatedArrayII([2,5,6,0,0,1,2], 3))

def nextPermutation(nums):
    if len(nums) == 1:
        return nums
    if len(nums) == 2:
        nums[0], nums[1] = nums[1], nums[0]

    d = {}
    maxsofar = nums[-1]
    j=len(nums)-1
    while j > 0:
        if nums[j-1] < nums[j]:
            break
        j=j-1
    if j == 0:
        return nums[::-1]
    i = j
    nums = nums[:j]+sorted(nums[j:])
    for i in range(j,len(nums)):
        if nums[i] > nums[j-1]:
            nums[j-1],nums[i] = nums[i], nums[j-1]
            break
    nums = nums[:j]+sorted(nums[j:])
    print(nums)


def validTicTacToe(board):
    b = "|".join(board)
    x, o = (any(p*3 in b[s::d] for s, d in ((0, 1), (0, 4), (1, 4), (2, 4),(0, 5),(2, 3))) for p in 'XO')
    print(x,o)
    m = b.count('X') - b.count('O')
    return (m == 0 and  not x ) or ( m == 1 and not o )
         
def simplifyPath(path):
    result = []
    if not path[0]=="/":
        return False
    
    for s in path[1:].split("/"):
        if s not in (".", "..",""):
            result.append(s)
        if s == "..":
            if len(result):
                result.pop()        
    
    return "/"+"/".join(result)

def canJumpBackTracking(nums):
    if len(nums) == 1:
        return True
    if nums[0] == 0:
        return False
    else:
        for i in range(1,nums[0]+1):
            if len(nums) <= i:
                continue
            if canJumpBackTracking(nums[i:]):
                return True
    return False

def canJump(nums):
    goal = len(nums)-1
    for i in range(len(nums)-1, -1, -1):
        if i+nums[i]>=goal:
            goal = i
    return goal==0

def uniquePathsII(grid):
    rows = len(grid)
    cols = len(grid[0])
    visited = [[0 for c in range(cols)] for r in range(rows)]
    paths = [0]

    def dfs(rr,cc,path):
        if rr < 0 or rr >= rows or cc < 0 or cc >= cols:
            return
        if rr==rows-1 and cc == cols-1:
            print(path)
            paths[0]+=1
            return
        visited[rr][cc]=1
        dfs(rr+1,cc,path+[(rr,cc)])
        dfs(rr,cc+1,path+[(rr,cc)])

    dfs(0, 0, [])
    print(paths)
    print(len(paths))

def UniquePathsIIDP(grid):
    rows = len(grid)
    cols = len(grid[0])
    dp = [[0 for c in range(cols)] for r in range(rows)]
    dp[0][0] = 1

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                dp[r][c] = 0
                continue
            if r==0 and c == 0:
                continue
            if (r==0) and (c!=0):
                dp[r][c] = dp[r][c-1]
            elif (c==0) and (r!=0):
                dp[r][c] = dp[r-1][c]
            else:    
                dp[r][c] = dp[r-1][c] + dp[r][c-1]
    print(dp)
    return dp[rows-1][cols-1]

def findPairs(nums, k):
    s = set()
    l = []
    d = {}
    # for i,v in enumerate(nums):
    #     d[v] = i
    for i, v in enumerate(nums):
        if k+v in d:
            l.append(sorted( [v,k+v] ) ) 
        if v-k in d:
            l.append(sorted((v, v-k)))
        d[v]=i
    for i in l:
        s.add( (i[0], i[1] ) )
    print(s)
    print(len(s))
    return len(s)


def searchInRotatedArray(nums, target):
    l = 0
    r = len(nums)-1 

    while l<=r:
        mid = (l+r)//2
        if nums[mid] == target:
            return mid
        if nums[l] <= nums[mid]:
            if nums[l] <= target < nums[mid]:
                r = mid-1
            else:
                l = mid+1 
        else:
            if nums[mid] < target <= nums[r]:
                l = mid+1
            else:
                r = mid-1 
    return l if nums[l] == target else -1


def removeNthNodeFromEnd(head, n):
    if not head or n == 0:
        return head
    curr = head 
    slow = head
    for i in range(n):
        curr=curr.next
    if not curr:
        return slow.next 
    while curr.next:
        curr=curr.next
        slow=slow.next
    slow.next = slow.next.next
    return head 


def rotateArray(nums, k):
    if k < -1:
        return nums
    if k == 0:
        return nums

    def Reverse(l,r,nums):
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l+=1
            r-=1
    nums.reverse()
    Reverse(0, k-1, nums)
    Reverse(k, len(nums)-1, nums)
    print(nums)
    return nums


class LRUCache(object):
    def __init__(self, capacity):
        self.d = defaultdict()
        self.q = deque()
        self.capacity = capacity

    def get(self, key): #return value or -1 
        if key in self.d:
            self.q.remove(key)
            self.q.appendleft(key)
            return self.d[key]
        else:
            return -1

    def put(self, key, value) : # return None modifies the LRU
        if key in self.d:
            self.get(key)
        else:
            self.q.appendleft(key)
            if len(self.q) > self.capacity:
                self.d.pop(self.q.pop())
        self.d[key] = value


def wordSearch(board, word):

    rows = len(board)
    cols = len(board[0])
    
    def exploreNeighbors(r, c, visited, idx ):
        dr = [-1,1,0,0]
        dc = [0,0,-1,1]
        if idx == len(word):
            return True 
        for i in range(4):
            rr = r+dr[i]
            cc = c+dc[i]
            if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
                continue
            if visited[rr][cc] or board[rr][cc]!=word[idx]:
                continue 
            if board[rr][cc] == word[idx]:
                visited[rr][cc] = 1
                if exploreNeighbors(rr, cc,  idx+1):
                    return True
                else:
                    visited[rr][cc] = 0

    for r in range(rows):
        for c in range(cols):
            if not visited[r][c] and board[r][c] == word[0]:
                visited = [[0 for c in range(cols)] for r in range(rows)]
                visited[r][c] = 1
                if exploreNeighbors(r, c, visited,  1):
                    return True
    return False
    
def searchRange(nums, target):
    firstidx = -1 
    secondidx = -1 
    l = 0 
    r = len(nums)-1 
    while l<=r:
        mid = (l+r)//2
        if nums[mid] == target:
            leftlow=0
            lefthigh = mid
            firstidx = mid 
            while leftlow<=lefthigh:
                leftmid = (leftlow+lefthigh)//2
                if nums[leftmid] == target:
                    firstidx = min(firstidx, leftmid)
                    lefthigh = leftmid-1
                else:
                    leftlow=leftmid+1
            rightlow = mid 
            righthigh = len(nums)-1 
            secondidx = mid
            while rightlow<=righthigh:
                rightmid = (rightlow+righthigh)//2
                if nums[rightmid] == target:
                    secondidx = max(rightmid, secondidx)
                    rightlow = rightmid+1
                else:
                    righthigh=rightmid-1 
            return[firstidx, secondidx]
        elif nums[mid] < target:
            l=mid+1
        else:
            r=mid-1

    return [firstidx, secondidx]

def minimumMovesForKnight(x, y):
    if x == 0 and y == 0:
        return 0
    moves = [[1,2],[-1,2],[1,-2],[-1,-2],[2,1],[-2,1],[2,-1],[-2,-1]]
    dq = deque()
    dq.append([0,0])
    count = 0
    board = [[0 for c in range(-302,302)] for r in range(-302,302)]
    while len(dq):
        l= len(dq)
        for i in range(l):    
            currx,curry = dq.popleft()
            if currx == x and curry == y:
                return count
            if board[currx][curry]:
                continue
            for dirr,diry in moves:
                nextx = currx+dirr
                nexty = curry+diry
                if not board[nextx][nexty]:
                    dq.append([nextx,nexty])
            board[currx][curry] = 1
        count+=1



def a_decorater_function(func):
    @wraps(func)
    def wrappedfunction():
        print("wrapping function")
        func()
        print("function wrapped")

    return wrappedfunction

@a_decorater_function
def a_function_needs_wrappping():
    print("a function needs wrapping")

a_function_needs_wrappping()

print("hi")
def zigzagConversion(s, numRows): #return string 
    matrix = [[0 for c in range(len(s))] for r in range(numRows)]

    L = len(s)
    r = 0
    c = 0 
    goDown = True
    for char in s:
        matrix[r][c] = char
        if goDown:
            r+=1 
            if r == numRows:
                r=numRows-2
                c=c+1
                if r != 0:
                    goDown = False
        else:
            r=r-1
            c=c+1
            if r == 0:
                goDown=True
    str = ""
    for r in range(numRows):
        for c in range(len(s)):
            if matrix[r][c]:
                str+=matrix[r][c]
        
    print(str)
    return str

def zigzagconversion2(s, numRows):
    if len(s) < numRows or numRows == 1:
        return s
    result = [""]* numRows
    print(result[0])
    index = 0
    dir = 1
    for char in s:
        result[index]+=char
        if index == 0:
            dir = 1
        elif index == numRows-1:
            dir = -1 
        
        index += dir
    return "".join(result)

def isBST(node):
    if not node:
        return True
    def preOrderTraversal(node, min, max):
        if not node:
            return True
        if node.val > max or node.val < min:
            return False
        l = preOrderTraversal(node.left, min, node.val)
        r = preOrderTraversal(node.right, node.val, max)
        return ( ( min < node.val < max ) and l and r )
    return preOrderTraversal(root, float("-inf"), float("inf"))

def isBST(node):
    if not node:
        return True
    
    def preOrderTraversal(node, min, max):
        if not node:
            return True
        if node.val > max or node.val < min:
            return False
        l = preOrderTraversal(node.left, min, node.val)
        r = preOrderTraversal(node.right, node.val, max)
        return ( ( min < node.val < max ) and l and r )
    
    return preOrderTraversal(root, float("-inf"), float("inf"))



def LargestBST(root):
    if not root:
        return None
    
    def PostOrderTraversal(node):
        if not node:
            return [True, 0, float("-inf"), float("inf")]
        
        lBst, lsize, lmin, lmax  = PostOrderTraversal(node.left)
        rBst, rsize, rmin, rmax  = PostOrderTraversal(node.right)
        
        if not node.left and not node.right:
            return [True, 1, node.val, node.val]

        if (not lBst) or (not rBst) or (lmax > node.val) or (rmin < node.val):
            cBst = False
            cSize = max( lsize, rsize )
            return [cBst, cSize, float("-inf"), float("inf")]

        cBst = True
        cSize = lsize + rsize + 1

        cmin = lmin if node.left else node.val 
        cmax = rmax if node.right else node.val 
        
        return [cBst, cSize, cmin, cmax]

    return PostOrderTraversal(root)

print(-3/2)

def calculate(s):
    if not len(s):
        return 0
    operation = "+"
    currentNumber = 0 
    stack = []
    for i, c in enumerate(s):
        if c.isdigit():
            currentNumber=currentNumber*10+int(c)
        if not c == " " and not c.isdigit() or i == len(s)-1:
            if operation == "-":
                stack.append(-currentNumber) 
            elif operation == "+":
                stack.append(currentNumber)
            elif operation == "*":
                stack.append(currentNumber * stack.pop())
            elif operation == "/":
                temp = stack.pop()
                sign = 1
                if temp < 0:
                    sign = -1
                temp = (temp//currentNumber)*sign
                stack.append(temp)
            operation = c 
            currentNumber = 0
    result = 0
    while len(stack):
        result+=stack.pop()
    return result


def search2D(matrix, target ):
    rows = len(matrix)
    
    def binarySearch(row, target):
        low = 0
        high = len(row)-1 
        while low <= high:
            mid = (low+high)//2
            if row[mid]==target:
                return True
            if row[mid] < target:
                low = mid+1
            else:
                high = mid-1 
        return False 

    for r in rows:
        if r[0] <= target <= r[-1]:
            if binarySearch(r, target):
                return True 
            else:
                return False 
    return False


def minimumSizeSubArraySum(nums, target):
    l = 0 
    r = 0
    L = len(nums)
    minlen = L+1
    for r in range(L):
        currsum = sum(nums[l:r+1])
        while currsum>=target: 
            minlen = min(minlen, r-l+1)
            l+=1
            currsum=sum(nums[l:r+1])
    return minlen

# print(minimumSizeSubArraySum(target = 7, nums = [2,3,1,2,4,3]))

def increasingTriplet(nums):
    first = nums[0]
    second = float("inf")
    for i in nums:
        if i > second:
            print(first, second, i)
            return True
        if first < i < second:
            second = i 
        if i < first:
           first = i
    return False

print(increasingTriplet([2,1,5,0,4,6]))


def boundaryTree(root):
    if not root:
        return []
    dq = collections.deque()
    dq.append(root)
    result = []
    resultLeft = []
    resultRight = []
    output = []
    def getLeafNodes(root):
        if not root:
            return 
        getLeafNodes(root.left)
        if root.left == None and root.right == None:
            output.append(root.val)
        getLeafNodes(root.right)
    
    def getLeftBoundary(root):
        if not root:
            return 
        if root.left:
            resultLeft.append(root.val)
            getLeftBoundary(root.left)
        elif root.right:
            resultLeft.append(root.val)
            getLeftBoundary(root.right)
        
    
    def getRightBoundary(root):
        if not root:
            return 
        if root.right:
            resultRight.append(root.val)
            getRightBoundary(root.right)
        elif root.left:
            resultRight.append(root.val)
            getRightBoundary(root.left)
        
    
    result.append(root.val)
    getLeftBoundary(root.left)
    getLeafNodes(root.left)
    getLeafNodes(root.right)
    getRightBoundary(root.right)
    return (result+resultLeft+output+resultRight[::-1])


def reverseLinkList(head):
    if not head:
        return None 
    curr = head
    prev = None
    while curr.next:
        next = curr.next
        curr.next = prev 
        prev = curr 
        curr = next
    curr.next = prev
    printList(curr)
    return (curr,head)

def reverseLinkedList2(head, m, n ):
    dummy = ListNode(-1, head )
    curr = head
    i= 1
    j = 1
    while j!=n:
        if i == m-1:
            prev = curr
        i+=1 
        j+=1 
        curr=curr.next
    
    nPlusOneNode = curr.next 
    curr.next = None
    prev.next, last = reverseLinkList(prev.next, nPlusOneNode)
    last.next = nPlusOneNode

    printList(dummy.next)
    return dummy.next



def mergeIntervals(intervals):

    intervals.sort()
    stack = [intervals[0]]
    for start, end in intervals[1:]:
        sStart, Send = stack.pop()
        if Send >= start:
            stack.append([min(sStart, start), max(Send, end)])
        else:
            stack.append([sStart, Send])
            stack.append([start, end])
    
    return stack 

def wordBreak(s, wordDict):
    #"leetcode"
    #len(s) = 8
    # L = 9 
    # dp[0, 0, 0, 0, 0, 0, 0, 0, 0] 
    L = len(s)+1
    dp = [0]*L
    dp[0] = 1
    for i in range(1, L):
        if s[0:i-1] in wordDict:
            dp[i] = True
        else:
            for j in range(i-1, -1, -1):
                if dp[j] and s[j:i] in wordDict:
                    dp[i] = True
                    break 
        return dp[-1]



def findKClosest(nums, k, x):
    # using binary search method, we should be able to find the l and r pointers
    # corner scenarios , if x < nums[0], result is first k elements from nums 
    # if x > nums[-1], result is last k elements from nums
    # if x is in between lets find l and r pointers positions, then we move l=l-1 and r=r+1
    # when diff (l-k) == diff(r-k) we move left pointer and keep r as it is 

    if x <= nums[0]:
        return nums[:k]
    if x >= nums[-1]:
        return nums[-k:]
    def findLAndR(nums):
        l = 0 
        r = len(nums)-1
        while l+1<r:
            mid = (l+r)//2
            if nums[mid] == x:
                l=mid
                r=mid
                break
            if nums[mid] < x:
                l = mid
            else:
                r = mid 
        return (l,r)
    result = []
    l,r = findLAndR(nums)
    while len(result) < k:
        if l < 0:
            result.append(nums[r])
            r=r+1
            continue
        if r >= len(nums):
            result.append(nums[l])
            l=l-1
            continue
        if (abs(x-nums[l]) <= abs(nums[r]-x)):
            result.append(nums[l])
            l=l-1 
        else:
            result.append(nums[r])
            r=r+1
    return sorted(result)


print(findKClosest([1,2,3,4,5], 4, -1 ))
print(findKClosest([1,2,3,4,5], 1, 6 ))
print(findKClosest([1,2,3,4,5], 3, 3.5 ))
print(findKClosest([1,2,3,4,5], 3, 3.7 ))
print(findKClosest([1,2,3,4,5], 3, 1.9 ))

class BTreeNode(object):
    def __init__(self, val, left=None, right=None, next=None):
        self.val   = val
        self.left  = left 
        self.right = right 
        self.next  = next 


def connectNodes(root):
    if not root:
        return None
    dq = deque()
    dq.append(root)
    output = []
    while len(dq):
        L = len(dq)
        Q = []
        for i in range(L):
            node = dq.popleft()
            if i != 0:
                Q[0].next = node
            Q[0] = node
            output.append(node.val)
            if node.left:
                dq.append(node.left)
            if node.right:
                dq.append(node.right)
        output.append("#")
    return output



def subArraySumEqualsK(nums, k):
    prefixSum= {0:1}
    total = 0
    count = 0
    for i in nums:
        total = total+nums[i]
        if (total-k) in prefixSum:
            count += prefixSum[total-k]
        if total in prefixSum:
            prefixSum[total]+=1
        else:
            prefixSum[total]=1

    return count

def findMaxlength(nums):
    cache = {0: -1}
    total = 0 
    max_so_far = 0 
    for i,v in enumerate(nums):
        total = total-1 if not v else total+1 
        if total in cache:
            maxlen = max(maxlen, i-cache[total])
        else:
            cache[total]=i
        
    return max_so_far


def checkInclusion(s1, s2):
    counter1 = collections.Counter(s1)
    for i, v in enumerate(s2):
        if v in s2:
            if i+len(s1) < len(s2)+1:
                counter2 = collections.Counter(s2[i:i+len(s1)])
                if counter2 == counter1:
                    return True
    return False


def findPeak(nums):
    low = 0 
    high = len(nums)-1 
    while low < high:
        mid = (low+high)//2
        if nums[mid] > nums[mid+1]:
            high = mid 
        else:
            low = mid+1
    return low
        

def numFriendRequests(ages):
    ages = sorted(ages)
    print(len(ages))
    def binarySearch(target, low, high):
        if ages[high] <= target:
            return high+1
        while low < high:
            mid = (low+high)//2
            if ages[mid] > target:
                high = mid
            else:
                low = mid+1
        return low 

    count = 0
    result = []
    for x in range(len(ages)-1, -1, -1):
        idx = binarySearch(0.5*ages[x]+7, 0, x-1)
        count = count+(x-idx)
        
    #     for j in range(idx, x):
    #         if ages[j]==ages[x]:
    #             result.append((ages[j], ages[x]))
    #         result.append((ages[x], ages[j]))
    print(count)
    # print(result)
    # print(len(result))

    # return result

def minInsertionsBracktes(s):
    stackOpen = []
    stackClose = [] 
    count = 0 
    for i in s:
        if i == ')':
            stackClose.append(i)
            if len(stackClose) == 2:
                stackClose = []
                if len(stackOpen) >=1:    
                    stackOpen.pop()
                else:
                    count +=1 
        else:
            if not len(stackClose):
                stackOpen.append(i)
            else:
                stackClose.pop()
                if len(stackOpen):
                    stackOpen.pop()
                    count+=1
                else:
                    count+=2
                stackOpen.append(i)
    if len(stackClose) and not len(stackOpen):
        count = count+2
    else:
        count = count+(2*len(stackOpen))
    return count



def eraseOverlapIntervals(intervals):
    intervals = sorted(intervals)
    stack = []
    for start,end  in intervals[::-1]:
        if not len(stack):
            stack.append([start,end])
        else:
            topstart, topend = stack.pop()
            if end>topstart:
                stack.append([topstart, topend])
            else:
                stack.append([topstart, topend])
                stack.append([start, end])
    return len(intervals) - len(stack)


def findTargetSumWays(nums, target):
    if sum(nums) < target:
        return 0 
    result = []
    def dfs(i, path):    
        if i == len(nums):
            if sum(path) == target:
                result.append(path)
        else:
            dfs(i+1, path+[nums[i]])
            dfs(i+1, path+[-nums[i]])

    dfs(0, [])
    print(result)


def compress(chars):
    L = len(chars)
    if L == 1:
        return chars
    currentchar = chars[0]
    result=[]
    result.append(currentchar)
    count = 1

    for r in range(1,L):
        if chars[r] == currentchar:
            count+=1
            del chars[r]
        else:
            chars = list(str(count))
            currentchar = chars[r]
            result.append(currentchar)
            count = 1 
            
    if count>1:
        result += list(str(count))
    return result 

def compressInplace(chars):
    if len(chars) == 1:
        return 1
    i = 0 
    j = 0 
    index = 0 
    while i < len(chars):
        j = i
        while j < len(chars) and chars[i]==chars[j]:
            j=j+1
        chars[index] = chars[i]
        index=index+1
        if j-i > 1:
            for c in str(j-i):
                chars[index] = c
                index+=1 
        i = j
    return index
    

def partitionEqualSubSetSum(nums):
    total = sum(nums)
    if total%2 == 1:
        return False 
    total = total//2
    dp = [[0 for _ in range(total+1)] for j in range(len(nums)+1)]
    for i in range(len(nums)+1):
        dp[i][0] = 1 
    for i in range(1,len(nums)+1):
        for j in range(1, len(total)+1):
            if j < nums[i-1]:
                dp[i][j] = dp[i-1][j]
            else:
                dp[i][j] = dp[i-1][j] or dp[i-1][j-nums[i-1]]

    return dp[-1][-1]



class TrieNode(object):
    def __init__(self): 
        self.children = defaultdict(TrieNode)
        self.endHere = False

def addWordTrie(root, word):
    curr = root
    for c in word:
        if not c in curr.children:
            curr.children[c] = TrieNode(c)
        curr = curr.children[c]
    curr.endHere = True


def addBoldTags(s, words):
    root = TrieNode()
    wordDict = defaultdict(int)

    for word in words:
        if word not in wordDict:
            wordDict[word] +=1 

    intervals = []
    for i in range(len(s)):
        for j in range(i, len(s)+1):
            if s[i:j] in wordDict:
                intervals.append([i,j])
    print(intervals)

    intervals = sorted(intervals)
    stack= [intervals[0]]
    for start, end in intervals[1:]:
        SStart, SEnd = stack.pop()
        if SEnd >= start:
            stack.append( [min(start, SStart), max(end, SEnd)])
        else:
            stack.append([SStart, SEnd])
            stack.append([start, end])
    print(stack) 
    res = ""
    startset = set()
    endset = set()
    for start, end in stack:
       startset.add(start)
       endset.add(end-1)
    
    for i in range(len(s)):
        if i in startset and i in endset:
            res=res+"<b>"+s[i]+"</b>"
        elif i in startset:
            res=res+"<b>"+s[i]
        elif i in endset:
            res=res+s[i]+"</b>"
        else:
            res=res+s[i]

    return res 


def maximumSwap(num):
    currentmax = 0
    nums = list(str(num))
    i = 0
    while i < len(nums) and nums[i] == '9':
        i+=1
    if i == len(nums):
        return num 
    for j in range(len(nums)-1, i-1, -1):
        if int(nums[j]) >= currentmax:
            currentmax = int(nums[j])
            currentMaxIndex  = j 
    for k in range(0, j+1):
        if int(nums[k]) < int(nums[currentMaxIndex]):
            nums[currentMaxIndex], nums[k] = nums[k], nums[currentMaxIndex]
            break 
    num = int("".join(nums))
    return num 

def maximumSwap2(num):
    
    nums = list(str(num))
    nums = [int(s) for s in nums]
    L = len(nums)
    currentMaxIndex = [0]*len(nums)
    currentMax = 0
    idx = L-1 
    for j in range(L-1, -1, -1):
        if nums[j] > currentMax:
            currentMaxIndex[j] = j
            currentMax = nums[j]
            idx = j
        else:
            currentMaxIndex[j] = idx
    
    for i in range(L):
        if nums[i] < nums[currentMaxIndex[i]]:
            nums[i], nums[currentMaxIndex[i]] = nums[currentMaxIndex[i]], nums[i]
            break
    
    num = int("".join([str(i) for i in nums]))
    return num


def findAllAnagrams(s, p):
    if len(s) < len(p):
        return []
    dp = defaultdict(int)
    dwindow = defaultdict(int)
    for i in p:
        dp[i]+=1
    for c in s[:len(p)]:
        dwindow[c]+=1
    
    start = 0
    end = len(p)
    result = []
    while start < (len(s)-len(p)+1):
        if dwindow == dp:
            result.append(start)
        if end < len(s):
            dwindow[s[start]]-=1
            if not dwindow[s[start]]:
                del dwindow[s[start]]
            dwindow[s[end]]+=1
            start+=1
            end+=1
        else:
            break
    return result

def longestSubStringWithKDistinctCharacters(s, k):
    L = len(s)
    d = defaultdict(int)
    res = 0
    if k > len(s):
        return res
    l = 0
    for idx, c in enumerate(s):
        if c not in d and len(d) == k:
            list_sorted_dict = sorted([(val,key) for key, val in d.items()], reverse=True)
            l, _ = list_sorted_dict.pop()
            if l == 0: 
                l = 1
            d=dict([(key,val) for val,key in list_sorted_dict])
        
        d[c] = idx
        res = max(res, idx-l+1)
    return res

l = "LOVELEETCODE"
d = dict([(l, i) for i, l in enumerate(l)] )
print(d)

def longestSubStrinwithKDistinct(s, k):
    L = len(s)
    l= 0
    r = 0 
    maxlen = 1
    d = {}
    for r in range(L):
        d[s[r]] = r
        if len(d) > k:
            idx_to_remove  = min(sorted(d.values()))
            del d[s[idx_to_remove]]
            l=idx_to_remove+1
            
        maxlen = max(maxlen, r+1-l)
    return maxlen

print(longestSubStrinwithKDistinct(s = "loveleetcode", k = 4))


def threeSumClosest(nums, target):
    nums.sort()
    diff = float("inf")
    for i in range(len(nums)-1):
        lo = i+1
        hi = len(nums)-1
        while lo < hi:
            curr_sum = nums[i]+nums[lo]+nums[hi]
            if abs(curr_sum-target) < abs(diff-target):
                diff = curr_sum
            if curr_sum < target:
                lo+=1 
            else:
                hi-=1
    return diff

def minimuminRotatedSortedArray(nums):
    L = len(nums) 
    lo = 0 
    hi = L-1 
    while lo < hi:
        m = (lo+hi)//2
        if m != 0 and m < L  and nums[m] < nums[m-1] and nums[m]>nums[m+1]:
            return nums[m]
        if nums[m] > nums[hi]:
            lo = m+1 
        else:
            hi = m-1 
    return nums[lo]


def evaluate(s):
    count = 1
    res = ""
    i = 0
    for i in range(len(s)-1):
        if s[i] == s[i+1]:
            count+=1 
        else:
            res = res+str(count)+s[i]
            count=1
    res = res+str(count)+s[i]
    return res

def countAndSay(n):
    res = "1"
    for _ in range(n-1):
        res = evaluate(res)
    return res


def diagonalTraverse(matrix):

    def valid(r, c, rows, cols):
        if r < 0 or c < 0 or r >= rows or c >= cols or visited[r][c]:
            return False
        return True

    result = []
    if not len(matrix):
        return result
    rows = len(matrix)
    cols = len(matrix[0])

    visited = [[0 for _ in range(cols)] for _ in range(rows)]
    d = collections.deque()
    d.append((0,0))
    while len(d):
        L = len(d)
        p = []
        for _ in range(L):
            (r,c) = d.popleft()
            p.append(matrix[r][c])
            if valid(r,c+1, rows, cols):
                d.append((r,c+1))
                visited[r][c+1]=1
            if valid(r+1, c, rows, cols):
                d.append((r+1,c))
                visited[r+1][c]=1
        print(p)
        if len(result)%2 == 1:
            result.append(p)
        else:
            result.append(p[::-1])


    return result

nums = [[1,2,3,4,5],[6,7],[8],[9,10,11],[12,13,14,15,16,17]]
rows = len(nums)
maxlen = max( [len(nums[r]) for r in range(rows)] )
print(maxlen)


def diagonalTraverse2(matrix):
    
    def valid(r, c, rows, cols):
        if r < 0 or c < 0 or r >= rows or c >= cols or visited[r][c] or matrix[r][c] == -1:
            return False
        return True

    result = []
    if not len(matrix):
        return result
    rows = len(matrix)
    
    maxlen = max( [len(row) for row in matrix] )
    for r, row in enumerate(matrix):
        for c in range(maxlen):
            if c >= len(row):
                matrix[r].append(-1)
    print(matrix)
    cols = len(matrix[0])

    visited = [[0 for _ in range(cols)] for _ in range(rows)]
    d = collections.deque()
    d.append((0,0))
    while len(d):
        L = len(d)
        p = []
        for _ in range(L):
            (r,c) = d.popleft()
            p.append(matrix[r][c])
            if valid(r+1, c, rows, cols):
                d.append((r+1,c))
                visited[r+1][c]=1
            if valid(r,c+1, rows, cols):
                d.append((r,c+1))
                visited[r][c+1]=1
        print(p)
        result=result+p
        
    return result


def LongestConsecutiveSequence(nums):
    d = defaultdict(list)
    for i in nums:
        curr = i-1
        left=[]
        while curr in d:
            left = [curr]+left
            curr-=1
        curr = i+1
        right = []
        while curr in d:
            right = right+[curr]
            curr+=1
        d[i] = left + [i] + right
    print(d)
    maxlen = max(len(v) for v in d.values())

    return maxlen

def knightDialer(n):

    moves = {0: [4,6], 
             1: [6,8],
             2: [7,9],
             3: [4,8],
             4: [3,9,0],
             5: [],
             6: [0,1,7],
             7: [2,6],
             8: [1,3],
             9: [2,4] }

    dp = [[0 for c in range(10)] for _ in range(n)] 
    for r in range(1,n):
        for c in range(0,10):
            if c == 5:
                dp[r][c] = 0
                continue
            if r == 1:
                dp[r][c] = len(moves[c])
            else:
                summ= 0 
                for pos in moves[c]:
                    summ += dp[r-1][pos]
                dp[r][c] = summ
    print(dp)
    return sum(dp[n-1])

import heapq as hq
def meetingRooms2(intervals):
    intervals = sorted(intervals)
    heap = [intervals[0][1]]
    heap = hq.heapify()
    for start, end in intervals[1:]:
        minimumMeetingTime = hq.heappop(heap)
        if start < minimumMeetingTime:
            hq.heappush(min(end, minimumMeetingTime))
    return len(hq)

def maximumSizeSubArraySumK(nums, k):
    nums = sorted(nums)
    summ = 0 
    max_len = 0 
    d = {0: -1}
    for i,v in enumerate(nums):
        summ = summ+v
        if summ not in d:
            d[summ] = i 
        if summ-k in d:
           max_len = max(max_len, i- d[summ-k] )
            
    return max_len

def verticalOrderTraversal(root):
    if not root:
        return []
    d = defaultdict(list)

    def preOrderTraversal(node, line):
        if not node:
            return
        d[line].append(node.val) 
        if node.left:
            preOrderTraversal(node.left, line-1)
        if node.right:
            preOrderTraversal(node.right, line+1)


    preOrderTraversal(root, 0)
    result = []
    for key in sorted(d.keys()):
        result.append(d[key])

    return result



def getMid(head):
    prevMid = None 
    while head and head.next:
        prevMid = head if prevMid == None else prevMid.next
        head = head.next.next
    mid = prevMid.next
    prevMid.next = None 
    return mid

def mergeList(left, right):
    dummy = ListNode(-1)
    p = dummy
    while left and right:
        if left.val < right.val:
            p.next = left
            left = left.next
        else:
            p.next = right
            right = right.next
    if left:
        p.next = left 
    else:
        p.next = right
    return dummy.next

def sortList(head):
    if not head or not head.next:
        return head
    mid = getMid(head)
    left = sortList(head)
    right = sortList(mid)
    return mergeList(left, right)


def pathSumIII(root, target):
    if not root:
        return 0
    curr_sum = 0
    count = [0]
    hash = defaultdict(int)
    def dfs(node, target, curr_sum):
        if not node:
            return 
        curr_sum += node.val
        
        if curr_sum == target:
            count[0]+=1

        count[0]+= hash[curr_sum-target]
        hash[curr_sum]+=1
        dfs(node.left, target, curr_sum)
        dfs(node.right, target, curr_sum)
        hash[curr_sum]-=1

    dfs( root, target, curr_sum)
    return count[0]



def LongestArithmaticSubSequence(A):
    hash = defaultdict(0)
    for i in range(len(A)):
        for j in range(i):
            diff = A[i]-A[j]
            if (diff,j) in hash:
                hash[(diff,i)]= hash[(diff,j)] + 1
            else:
                hash[(diff, i)] = 2
        ans = max(ans, hash[(diff,i)])
    return ans 

def isBipartite(graph):
    d = collections.defaultdict(list)
    for i, v in enumerate(graph):
        d[i] = []
        for n in v:
            d[i].append(n)
    color = defaultdict(int)
    def isNodeBipartite(node):
        for neighbor in d[node]:
            if neighbor in color:
                if color[neighbor] == color[node]:
                    return False 
            else:
                color[neighbor] = ~color[node]
                if not isNodeBipartite(neighbor):
                    return False
            return True

    '''
        we need to traverse all nodes of graph and make sure all 
        satisfies the condition
    '''
    for node in d:
        if not isNodeBipartite(node):
            return False
    return True    


def LongestRepeatinCharacterReplacement(s, k):
    arr = [0]*26
    



arr = [10,5,-3,3,2,None,11,3,-2,None,1]
root = createTree(None,0,len(arr), arr)
targetSum = 8
print(pathSumIII(root, targetSum))




arr = [3,9,8,4,0,1,7] 
n = len(arr)
i = 0 
root = createTree(None, i, n, arr)
print(verticalOrderTraversal(root))


print(knightDialer(3))

print(LongestConsecutiveSequence([100,4,200,1,3,2]))
print(LongestConsecutiveSequence([0,3,7,2,5,8,4,6,0,1]))

print( diagonalTraverse2( [[1,2,3,4,5],[6,7],[8],[9,10,11],[12,13,14,15,16]]) )


print(countAndSay(5))


print(maximumSwap2(2736))
print(maximumSwap2(98368))

print(addBoldTags("abcdef" ,["a","c","e","g"]))

# print(addBoldTags("aaabbcc", ["aaa","aab","bc"]))


findTargetSumWays(nums = [1,1,1,1,1], target = 3)


eraseOverlapIntervals([[1,2],[2,3],[3,4],[1,3]])
minInsertionsBracktes(")))))))")
minInsertionsBracktes("(()))(()))()())))")

# print(numFriendRequests([16,16]))

# print(numFriendRequests([16,17,18]))
print(numFriendRequests(arr))
print(mergeIntervals([[1,3],[2,6],[8,10],[15,18]]))


head = createLinkedList([1,2,3,4,5])
printList(reverseLinkedList2(head, 2, 4 ))


root = createTree( None, 0, 7 ,[1, None, 2, None, None, 3, 4])
boundaryTree(root)

print(calculate("14-3/2"))

arr = [10,5,15,1,8,None,7]
root = createTree(None, 0, len(arr), arr)

print(LargestBST(root))


print(zigzagconversion2("ABCDEF",3 ))

print(zigzagConversion("ABCDEF",2))
print(zigzagConversion("PAYPALISHIRING", 4))
print(zigzagConversion("ABCDEF",2))

print(minimumMovesForKnight(2,112))

rotateArray([1,2,3,4,5,6,7], 3)

findPairs( [1,2,4,4,3,3,0,9,2,3], 3 )
UniquePathsIIDP([[0,0,]])

UniquePathsIIDP([[0,0,0,0],
                 [0,0,1,0],
                 [0,0,0,0],
                 [0,0,0,0],
                 [0,0,0,0]])


print(canJump([3,2,1,0,4]))

print(simplifyPath("/a/./b/../../c"))
print(simplifyPath("/home/"))
print(simplifyPath("/../"))
print(simplifyPath("/home//foo/"))

print(validTicTacToe( ["XOX",
                       "OXX",
                       "OXO"]))
nextPermutation([1,2,3])

print(isOneDistance("abc", "abc"))
print(isOneDistance("abc", "ab"))
print(isOneDistance("abc", "a"))


longestPalindrome("abcab")
arr = [2,1,3]
root = None
root = createTree(root, 0, len(arr), arr)
print(validateBST(root))

print("Answer")
#print(numDecoding("1106"))
print(numDecoding("226"))
print("Answer")
print(numDecoding("10"))
print("Answer")
print(numDecoding("06"))



reverseString("the sky is blue")
reverseString("  hello world  ")
reverseString("a good   example")
reverseString("  Bob    Loves  Alice   ")


arr = [1,2,3,4,5,6,7]
arr = [1, None,2]
root = None
root = createTree(root, 0, len(arr), arr)
low = 7 
high = 15


print(closestValue(root, 3.428571))
rangeSumBST(root, low, high)
print("InOrderTraversal ")
InOrderTraversal(root)
print("\nIterative InOrderTraversal ")
iterativeInOrderTraversal(root)
print("\nPreOrderTraversal")
PreOrderTraversal(root)
print("\nIterative PreOrderTraversal ")
iterativePreOrderTravsersal(root)
print("\nPostOrderTravsersal")
PostOrderTraversal(root)
print("\nIterative Post Order Travsersal")
iterativePostOrderTraversal(root)
arr = [1,2,3,4,None,None,5,6,None,None, None, None, None, None, 7]
# arr = [1,2,3,4]
root = None
root = createTree(root, 0, len(arr), arr)

print("\nLevelOrderTraversal ")
print(levelOrderTraversal(root))

print("\n Height of tree")
print(height_of_tree(root))

print("\n Find Leaves")
# findleaves(root)
print(find_leaves_another_approach(root))

# grayCode(4)


# print(ArraySizeToHalf([7,7,7,7,7,7]))
# print(ArraySizeToHalf([3,3,3,3,5,5,5,2,2,7]))
# print(ArraySizeToHalf([1,9]))
# print(ArraySizeToHalf([1000,1000,3,7]))
# print(ArraySizeToHalf([1,2,3,4,5,6,7,8,9,10]))
mergeIntervals([[1,4],[4,5]])


print(root)




