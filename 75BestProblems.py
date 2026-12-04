
from collections import defaultdict
from collections import deque
import collections
import heapq

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val 
        self.left = left 
        self.right = right 

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val 
        self.next = next
        
#Problem 1  2 sum 
def twoSum(nums, target):
    d = defaultdict(int)
    for i, v in enumerate(nums):
        if target-v in d:
            return [i, d[target-v]]
        d[v] = i
    return []

#Problem2 : Best time to buy and sell stock
def maxProfit(prices):
    maxprofit = 0 
    minprice = float("int")
    for price in prices:
        if price < minprice:
            minprice = price
        else:
            maxprofit = max(price-minprice, maxprofit)
    return maxprofit

def maxProfit2(prices):
    maxProfitSoFar= [0]*len(prices)
    for i in range(1,len(prices)):
        if prices[i]<prices[i-1]:
            maxProfitSoFar[i] = maxProfitSoFar[i-1]
        else:
            maxProfitSoFar[i] = maxProfitSoFar[i-1]+(prices[i]-prices[i-1])
    return maxProfitSoFar[-1]


def productExceptSelf(nums):
    ltor=[1]*len(nums)
    for i in range(1,len(nums)):
        ltor[i] = (nums[i-1]*ltor[i-1])
    rtol=[0]*len(nums)
    rtol[-1]=1
    for i in range(len(nums)-2, -1, -1):
        rtol[i] = nums[i+1]*rtol[i+1]
    result = [v*rtol[i] for i,v in enumerate(ltor)]
    return result

print(productExceptSelf([1,2,3,4]))


def maxSubArray(nums):
    rows = len(nums)
    cols = len(nums)
    dp = [[0 for i in range(rows)] for j in range(cols)]
    result = None
    maxsum = float("-inf")
    for i in range(rows):
        for j in range(cols):
            if i == j:
                dp[i][j] = nums[j]
            else:
                dp[i][j] = dp[i][j-1]+nums[j]
            if dp[i][j] > maxsum:
                maxsum = dp[i][j]
    return maxsum

def maxProduct(nums):
    if len(nums)==1:
        return nums[0]
    currmax = currmin = maxProduct =nums[0]
    for num in nums[1:]:
        temp = currmax
        currmax= max(currmax*num, currmin*num, num)
        currmin= min(temp*num, currmin*num, num)
        maxProduct = max(currmax, maxProduct)
    return maxProduct


def findMinimumInRotatedSortedArray(nums):
    l=0
    r=len(nums)-1
    if nums[0] <nums[r]:
        return nums[0]
    while l<r:
        mid = (l+r)//2
        if mid != 0 and mid !=len(nums)-1 and nums[mid-1] > nums[mid] < nums[mid+1]:
            return nums[mid]
        if nums[mid] > nums[r]:
            l=mid+1
        else:
            r=mid-1
    if l==r:
        return nums[l]
    
def searchInRotatedSortedArray(nums, target):
    l = 0
    r = len(nums)-1 
    while l<r:
        mid = (l+r)//2
        if nums[mid]==target:
            return mid
        if nums[l] <= nums[mid]:
            if nums[l]<=target<=nums[mid]:
                r=mid-1
            else:
                l=mid+1
        elif nums[mid] <= nums[r]:
            if nums[mid]<=target<=nums[r]:
                l=mid+1
            else:
                r=mid-1

    return l if nums[l]==target else -1

def twoSum(nums, target):
    if len(nums) < 2:
        return []
    d = defaultdict(int)
    for i, v in enumerate(nums):
        if target-v in d:
            return (v, target-v)
        d[v]+=1
    return []

def threeSum(nums):
    result = set()
    for i, v in enumerate(nums):
        twoValues = twoSum(nums[i+1:], -v)
        if len(twoValues):
            result.add((v,twoValues[0], twoValues[1]))
    return [list(i) for i in result]

print(threeSum([-1,0,1,2,-1,-4]))

def maxArea(heights):
    currmax = 0
    i = 0
    j = len(heights)-1
    while i < j:
        if heights[i] < heights[j]:
            currmax = max(currmax, (j-i)*heights[i])
            i+=1
        else:
            currmax = max(currmax, (j-i)*heights[j])
            j-=1
    return currmax


def mergeInterval(intervals):
    #logic to merge Interval
    mergedIntervals = []
    intervals.sort()
    for curr in intervals:
        while len(mergedIntervals) and curr[0]<=mergedIntervals[-1][1]:
            top = mergedIntervals.pop()
            curr = [min(curr[0], top[0]), max(curr[1], top[1])]
        mergedIntervals.append(curr)
    return mergedIntervals

def canAttendMeetings(intervals):
    intervals.sort()
    for i in range(0,len(intervals)-1):
        if intervals[i][1] >= intervals[i+1][0]:
            return False
    return True

def minMeetingRooms(intervals):
    if not len(intervals):
        return 0
    intervals.sort()
    # minMeetingRooms = 1
    endTimes = [intervals[0][1]]
    for start,end in intervals[1:]:
        minimumEndTime = heapq.heappop(endTimes)
        if start < minimumEndTime:
            heapq.heappush(endTimes, end)
        else:
            heapq.heappush(endTimes, min(minimumEndTime, end))
    return len(endTimes)

def eraseOverlapIntervals(intervals):
    if not len(intervals):
        return 0
    intervals.sort()
    currentMax = intervals[0][1]
    count = 0
    for start, end in intervals[1:]:
        if start < currentMax:
            currentMax = min(currentMax, end)
            count+=1
        else:
            currentMax = end
    return count

def insertInterval(intervals, newInterval):
    intervals.append(newInterval)
    intervals.sort()
    result = []
    for curr in intervals:
        while len(result) and curr[0] <= result[-1][1]:
            top = result.pop()
            curr = [min(curr[0], top[0]), max(curr[1], top[1])]
        result.append(curr)
    print(result)
    return result

def createLinkedList(arr):
    head = None
    for i in arr:
        node = ListNode(i)
        if not head:
            head = node
        else:
            curr = head 
            while curr.next:
                curr = curr.next
            curr.next = node
    return head

def printList(head):
    if not head:
        return 
    curr = head 
    while curr.next:
        print(curr.val, end="->")
        curr=curr.next
    print(curr.val)

def reverseLinkList(head):
    if not head:
        return None
    prev = None
    curr = head
    while curr.next:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    curr.next = prev
    head = curr
    return head
    
def detectCycle(head):
    if not head:
        return None
    slow = head
    fast = head
    while slow and fast:
        if slow == fast:
            return True
        slow = slow.next 
        if fast.next:
            fast = fast.next.next
    return False

def mergeTwoLists(l1, l2):
    if not l1:
        return l2
    if not l2:
        return l1
    if l1.val < l2.val:
        l1.next = mergeTwoLists(l1.next, l2)
        return l1
    else:
        l2.next = mergeTwoLists(l1, l2.next)
        return l2

def mergeKList(lists):
    while len(lists)>1:
        l1 = lists.pop()
        printList(l1)
        l2 = lists.pop()
        printList(l2)
        l3 = mergeTwoLists(l1, l2)
        printList(l3)
        lists.append(l3)
    return lists[0]

def createTree(root, arr, i, n):
    if i < n:
        if arr[i] != None:
            root = TreeNode(arr[i])
            root.left = createTree(root.left, arr, 2*i+1, n)
            root.right = createTree(root.right, arr, 2*i+2, n)
    return root 

def levelOrderTraversal(root):
    if not root:
        return
    d = collections.deque()
    d.append(root)
    while len(d):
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

def maxdepth(root):
    if not root:
        return 0 
    return 1+(max(maxdepth(root.left), maxdepth(root.right)))

def isSameTree(p, q):
    if not p and not q:
        return True
    if not p or not q:
        return False
    return p.val == q.val and isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

def invertTree(root):
    if not root:
        return 
    def helper(node):
        if not node:
            return 
        node.left, node.right = node.right, node.left
        helper(node.left)
        helper(node.right)
        return node

    return helper(root)

# def maximumPathSum(root):


def maxSumAtEachChild(root):
    if not root:
        return 0
    def helper(node):
        if not node:
            return 0
        leftSum = helper(node.left)
        rightSum = helper(node.right)
        print("node: ", node.val + leftSum + rightSum)
        return node.val+leftSum+rightSum
    return helper(root)

class Solution(object):
    max_path_sum = float("-inf")
    def maxPathSum(self, root): 
        if not root:
            return 0
        self.pathSum(root)
        return self.max_path_sum

    def pathSum(self, node):
        if not node:
            return 0
        leftSubTreeSum = max(0, self.pathSum(node.left))
        rightSubTreeSum = max(0, self.pathSum(node.right))
        self.max_path_sum = max(self.max_path_sum, leftSubTreeSum+rightSubTreeSum+node.val)
        return max(leftSubTreeSum, rightSubTreeSum)+node.val

def isSimilarTree(p,q):
    if not p and not q:
        return True
    if (not p or not q):
        return False
    return p.val == q.val and isSimilarTree(p.left, q.left) and isSimilarTree(p.right, q.right)

def isSubRootTree(root1, root2):
    if not root1:
        return False
    if not root2:
        return True
    d= deque()
    d.append(root)
    while len(d):
        node = d.popleft()
        if isSimilarTree(node, root2):
            return True
        if node.left:
            d.append(node.left)
        if node.right:
            d.append(node.right)
    return False


def buildTree(preOrder, inOrder):
    if not len(preOrder) or not len(inOrder):
        return None 
    root = None
    root = TreeNode(preOrder[0])
    if len(inOrder) == 1:
        return root
    centerNode = inOrder.index(preOrder[0])
    leftInOrder = inOrder[:centerNode]
    leftPreOrder = preOrder[1:len(leftInOrder)+1]
    root.left = buildTree(leftPreOrder, leftInOrder)
    
    rightInOrder = inOrder[centerNode+1:]
    rightPreOrder = preOrder[-len(rightInOrder):]
    root.right = buildTree(rightPreOrder, rightInOrder)
    return root


def isValidBST(root):
    if not root:
        return False
    mAx = [float("-inf")]
    def inorder(node):
        if not node:
            return True
        if not inorder(node.left):
            return False
        if node.val < mAx[0]:
            return False
        else:
            mAx[0] = node.val
            print(mAx[0])
        return inorder(node.right)

    return inorder(root)

def lowestCommonAncestor(root, p , q):
    if not root:
        return None
    v1, v2 = min(p,q), max(p,q)
    if  v1 <= root.val <= v2:
        return root
    if root.val < v1:
        return lowestCommonAncestor(root.right, p, q)
    return lowestCommonAncestor(root.left, p, q) 
    
def setZeroes(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    rowsSet = set()
    colsSet = set()
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == 0:
                rowsSet.add(r)
                colsSet.add(c)

    for r in range(rows):
        for c in range(cols):
            if r in rowsSet or c in colsSet:
                matrix[r][c] = 0
    return None


def spiralOrder(A):
    rows = len(A)
    cols = len(A[0])
    visited = [[0 for c in range(cols)] for r in range(rows)]
    output = []
    def dfs(rr, cc, rows, cols):
        if rr < 0 or cc < 0:
            return 
        if rr >= rows or cc >= cols:
            return
        if visited[rr][cc]:
            return
        visited[rr][cc] = 1   
        print(A[rr][cc])
        output.append(A[rr][cc])
        dfs(rr, cc+1, rows, cols)
        dfs(rr+1, cc, rows, cols)
        dfs(rr, cc-1, rows, cols)
        dfs(rr-1, cc, rows, cols)
        
    dfs(0,0, rows, cols)
    return output

def rotate(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    stack = []
    A = []
    for c in range(cols):
        for r in range(rows):
            stack.append(matrix[r][c])
        arow = []
        while len(stack):
            arow.append(stack.pop())
        A.append(arow)

    matrix = A
    print(matrix)


def wordSearchInMatrix(matrix, word):
    rows = len(matrix)
    cols = len(matrix[0])
    
    def explore_neighbors(r, c, rows, cols, visited, idx):
        dr = [1, -1, 0, 0 ]
        dc = [0,  0, 1, -1]
        #down, up, right, left
        if idx == len(word):
            return True
        for i in range(4):
            rr = r+dr[i]
            cc = c+dc[i]
            if rr < 0 or cc < 0:
                continue
            if rr >= rows or cc >= cols: 
                continue
            if visited[rr][cc] or matrix[rr][cc]!=word[idx]:
                continue
            if word[idx] == matrix[rr][cc]:
                visited[rr][cc] = 1
                if explore_neighbors(rr, cc, rows, cols, visited,idx+1 ):
                    return True
                else:
                    visited[rr][cc] = 0

    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == word[0]:
                visited = [[0 for _ in range(cols)] for _ in matrix]
                if explore_neighbors(r,c,rows,cols,visited, 1):
                    return True
    return False
# #pwwkew
# s e

# d{
#     p : 0,
#     w : 1,

# }
# currlen 2 
# longest 2
def lengthOfLongestSubString(s):
    L = len(s)
    startidx = 0 
    endidx = 0
    longest = 0 
    d = defaultdict(int)
    while endidx < L:
        if s[endidx] not in d:
            d[s[endidx]] = endidx
            longest = max(longest, len(d))
            endidx+=1
        else:
            d.pop(s[startidx])
            startidx+=1 
    return longest

def lengthOfLongestSubstring(s):
    L = len(s)
    l,r = 0,0
    longest = 0
    d= defaultdict(int)
    for r in range(L):
        while s[r] in d:
            d.pop(s[l])
            l+=1
        d[s[r]]=r
        longest= max(longest, len(d))
    return longest

def characterReplacement(word, k):
    L = len(word)
    s = 0
    maxlen = 0
    hash = defaultdict(int)
    for e in range(L):
        hash[word[e]]+=1
        while ( (e-s+1) - max(hash.values()) > k):
            hash[word[s]]-=1
            s=s+1
        maxlen = max(maxlen, e-s+1)
    return maxlen

s = "ABCD"
countS = collections.Counter(s)
t = "AGVFBJHC"
countT = collections.Counter(t)
print(countS['A'])
print(countT['A'])
print()
if all([ (countS[i] <= countT[i]) for i in s ]):
    print("yes")
else:
    print("no")

def minWindow(S, T):
    L = len(S)
    if len(T) > len(S):
        return ""
    if S == T:
        return S
    l,r, = 0,0 
    minLen = float("inf")
    countT = collections.Counter(T)
    finalL = 0
    finalR = 0
    def containsT(s):
        countS = collections.Counter(s)
        return all([(countT[i] == countS[i]) for i in T])
    
    for r in range(L):
        substr = S[l:r+1]
        while l<=r and len(substr)>= len(T) and containsT(substr):
            if len(substr) < minLen:
                finalL = l
                finalR = r
                minLen = len(substr)
            l=l+1
            substr = S[l:r+1]
    
    # print(minLen)
    return(S[finalL:finalR+1])

def isAnagram(word1, word2):
    if len(word1) == len(word2):
        countS = collections.Counter(word1)
        countT = collections.Counter(word2)
        return all([countS[i]==countT[i] for i in word1])
    return False

def groupAnagrams(strs):
    d = defaultdict(list)
    for word in strs:
        d["".join(sorted(word))].append(word)
    return list(d.values())

def removeZeroes(array):
    if not len(array):
        return 0
    l = 0
    r = len(array)-1 
    count = 0
    while l<=r:
        if array[l]==0 and array[r]!=0:
            array[l], array[r] = array[r], array[l]
            r=r-1
        if array[l]!=0:
            count+=1
        l+=1        
    return array

# 4 
#  [1,2,3,1], [1,3,2,1], [2,1,3,2], [2,3,1,2], [3,1,2,3], [3,2,1,3]

# So there can be 24 such combinations.. [1,2,3,4], [1,2,4,3], [1,3,2,4], [1,] 
# we will start with dfs and start creating lists, 
# while inserting element in list we will check the index of element to be inserted, if it is less than gap, 
# we will not insert it and simply return 

def shuffle(numberOfSongs, betweenRepeat, sizeOfPlaylist):
    nums=[i for i in range(1,numberOfSongs+1)]
    #nums = [1,2,3]
    s = set()
    def dfs(j ,i, current):
        if  len(current)==sizeOfPlaylist:
            s.add("".join(current))
            print(current)
        else:
            for j in range(i, len(nums)):
                k = str(nums[j])
                if k in current and (len(current) - current.index(k) < betweenRepeat):
                    continue
                else:
                    dfs(j, i, current+[str(nums[j])] )

    for i in range(len(nums)):
        dfs(0, i, [])   
    print(s)





shuffle(3, 3, 4)


print(removeZeroes([0,1,0,3,12]))

print(groupAnagrams(["eat","tea","tan","ate","nat","bat"]))
print(groupAnagrams([""]))
print(groupAnagrams(["a"]))
minWindow("aa","aa")



print(characterReplacement("AABABBA", 1))


print(lengthOfLongestSubString("bbbb"))

matrix = [["A","B","C","E"],["S","F","E","S"],["A","D","E","E"]]
word = "ABCESEEEFS"
wordSearchInMatrix(matrix, word)
matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
rotate(matrix)

print(spiralOrder(matrix))

setZeroes(matrix)

arr = [5,1,4,None,None,3,6]
arr2 = [3,9,21, None, None, 15, 7]
root = None
root = createTree(root, arr, 0, len(arr))
print(isValidBST(root))
root2 = None 
root2 = createTree(root2, arr2, 0, len(arr2))
# sumAtEachNode(root)
sol = Solution()
print( sol.maxPathSum(root) )

root = buildTree([3,9,20,15,7], [9,3,15,20,7])
levelOrderTraversal(root)

levelOrderTraversal(root)
levelOrderTraversal(invertTree(root))

print(isSameTree(root, root2))

print(maxdepth(root))

arr1 = [1,2,3]
arr2 = [1,3,4]
arr3 = [1,4,5]

head1 = createLinkedList(arr1)
head2 = createLinkedList(arr2)
head3 = createLinkedList(arr3)
printList(head1)
printList(head2)
printList(head3)
# printList(mergeTwoLists(head1, head2))
printList(mergeKList([head1, head2, head3]))

# printList(reverseLinkList(head))

insertInterval( [[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8] )
print(minMeetingRooms([[5,8],[6,8]]))
print(minMeetingRooms([[0,30],[5,10],[15,20]]))
print(minMeetingRooms([[7,10],[2,4]]))

print(searchInRotatedSortedArray([3,1], 0))

findMinimumInRotatedSortedArray([2,1])
print(maxSubArray([3,-2,8]) )
print(maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))