from collections import Counter, deque
from collections import defaultdict
import collections
from os import close
import sys
import math
import heapq
from typing import Collection 

class Node(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def createTree(root, arr, i, n):
    if i < n:
        if arr[i] != None:
            root = Node(arr[i])
            root.left = createTree(root.left, arr, 2*i+1, n)
            root.right = createTree(root.right, arr, 2*i+2, n)

    return root

def inOrderTraversal(root):
    if not root:
        return 
    inOrderTraversal(root.left)
    print(root.val, end=" ")
    inOrderTraversal(root.right)

def preOrderTraversal(root):
    if not root:
        return 
    print(root.val, end=" ")
    preOrderTraversal(root.left)
    preOrderTraversal(root.right)

def postOrderTraversal(root):
    if not root:
        return 
    postOrderTraversal(root.left)
    postOrderTraversal(root.right)
    print(root.val, end=" ")

def levelOrderTraversal(root):
    if not root:
        return 
    d = deque()
    d.append(root)
    while len(d):
        node = d.popleft()
        print(node.val , end=" ")
        if node.left:
            d.append(node.left)
        if node.right:
            d.append(node.right)

def printTree(root):
    if not root:
        return 
    d = collections.deque()
    d.append(root)
    result = []
    while d:
        p = []
        for i in range(len(d)):
            node = d.popleft()
            p.append(node.val)
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
        result.append(p)
    print(result)

def getLonelyNodes(root):
    if not root:
        return []
    d = collections.deque()
    d.append(root)
    result = []
    while len(d):
        node = d.popleft()
        if node.left and node.right:
            d.append(node.left)
            d.append(node.right)
        elif node.left:
            d.append(node.left)
            result.append(node.left.val)
        elif node.right:
            d.append(node.right)
            result.append(node.right.val)
    return result

def increasingBST(root):
    p = []
    def inOrderTraversal(node):
        if not node:
            return 
        inOrderTraversal(node.left)
        p.append(node)
        inOrderTraversal(node.right)

    inOrderTraversal(root)
    for i in range(len(p)-1):
        p[i].right = p[i+1]
        p[i].left = None
    p[-1].left = None 
    root = p[0]
    return root

def searchBST(root, val):
    if not root:
        return None
    if root.val == val:
        return root 
    if root.val > val:
        return searchBST(root.left, val)
    else:
        return searchBST(root.right, val)
    return None

def sumOfRootToLeaf(root):
    if not root:
        return 
    result = []

    def dfs(node, summ):
        if not node:
            return
        summ+=node.val
        if not node.left and not node.right:
            result.append(summ)
            return
        dfs(node.left, summ)
        dfs(node.right, summ)
    dfs(root, 0)
    print(result)

def sumRootToLeafBinary(root):
    if not root:
        return 0
    result = []
    paths = []
    def dfs(node, path):
        if not node:
            return
        if not node.left and not node.right:
            result.append(int("".join(path), 2))
            paths.append(path)
            return
        if node.left:
            dfs(node.left, path+[str(node.left.val)])
        if node.right:
            dfs(node.right, path+[str(node.right.val)])
    dfs(root, [str(root.val)])
    return sum(result)

def depthOfBinaryTree(root):
    if not root:
        return 0
    return 1+max(depthOfBinaryTree(root.left), depthOfBinaryTree(root.right))

def invertTree(root):
    if not root:
        return None
    #preOrderTraversal of Binary tree
    #process root's left and right 
    #call inverts on left and right subtrees recursively
    def helper(node):
        if not node:
            return
        node.left, node.right = node.right, node.left
        helper(node.left)
        helper(node.right)
        return node
    return helper(root)

def isUnivalTree(root):
    if not root:
        return True
    val = [root.val]
    def helper(node):
        if not node:
            return True
        if node.val == val[0]:
            return helper(node.left) and helper(node.right)
        else:
            return False
    return helper(root)

def averageOfLevels(root):
    if not root:
        return []
    d = deque()
    d.append(root)
    result = []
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
        result.append(sum(p)/len(p))
    return result

def leafSimilar(root1, root2):
    seq1 = []
    seq2 = []

    def isLeafNode(node):
        return not node.left and not node.right

    def dfs(node, seq):
        if not node:
            return
        if isLeafNode(node):
            seq.append(node.val)
            return seq
        dfs(node.left, seq)
        dfs(node.right, seq)
        return seq
    seq1 = dfs(root1, [])
    print(seq1)
    seq2 = dfs(root2, [])
    print(seq2)

    return seq1 == seq2

class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None
def sortedArrayToBST(nums):
    if not len(nums):
        return None
    l = 0
    r = len(nums)-1

    if l <= r:
        mid = (l+r)//2
        node = TreeNode(nums[mid])
        node.left = sortedArrayToBST(nums[:mid+1])
        node.right = sortedArrayToBST(nums[mid+1:])
        return node

def findTarget(root, k):
    if not root:
        return None
    d = set()
    def findSum(node, d):
        if not node:
            return False
        if (k - node.val) in d:
            return True
        d.add(node.val)
        return findSum(node.left, d) or findSum(node.right, d)
    
    return findSum(root, d)

def tree2str(root):
    if not root:
        return ""
    def preOrder(node):
        if not node:
            return ""
        if node.left and node.right:
            left = "(" + preOrder(node.left) + ")"
            right = "(" + preOrder(node.right) + ")"
        elif node.left and not node.right:
            left = "(" + preOrder(node.left) + ")"
            right = ""
        elif node.right and not node.left:
            left = "()"
            right = "(" + preOrder(node.right) + ")"
        else:
            left =  right = ""
        return node.val + left + right 
    return preOrder(root)
    
def getMinimumDifference(root):
    if not root:
        return
    diff = [None, sys.maxsize]

    def dfs(node):
        if not node:
            return 
        dfs(node.left)
        if diff[0] == None:
            diff[0] = node.val
        elif abs(node.val - diff[0]) < diff[1]:
            diff[1] = abs(node.val - diff[0])
        diff[0] = node.val
        dfs(node.right)

    dfs(root)
    return diff[1]

def rootToLeafPath(root):
    if not root:
        return 
    paths = [] 
    def dfs(node, path):
        if not node.left and not node.right:
            paths.append(path)
            return 
        if node.left:
            dfs(node.left, path+[node.left.val])
        if node.right:
            dfs(node.right, path+[node.right.val])
    dfs(root, [root.val])
    return paths
    print(paths)

def sameTree(root1, root2):
    if not root1 and not root2:
        return True
    if (root1 and not root2) or (root2 and not root1):
        return False
    return root1.val == root2.val and sameTree(root1.left, root2.left) and sameTree(root1.right, root2.right)

def findTilt(root):
    if not root:
        return 0
    result = []
    def postOrder(node):
        if not node:
            return 0
        leftSum = postOrder(node.left)
        rightSum = postOrder(node.right)
        result[0] += (abs(leftSum - rightSum))
        return node.val +leftSum +rightSum

    postOrder(root)
    return result[0]

def Lca(root, p, q):
    if not root:
        return 
    v1, v2 = min(p.val, q.val), max(p.val, q.val)
    if v1 <= root.val <= v2:
        return root 
    if v1 < root.val:
        return Lca(root.left, p, q)
    return Lca(root.right, p, q)
    

def sumOfLeftLeaves(root: TreeNode):
    if not root:
        return 0 
    summ = [0]
    def isLeaf(node):
        return (not node.left and not node.right)
    def dfs(node, isLeft):
        if not node:
            return 0
        if isLeft and isLeaf(node):
            summ[0] += node.val
        dfs(node.left, True)
        dfs(node.right, False)
    dfs(root, False)
    return summ[0]

def isCousins(root, x, y):

    if not root:
        return None
    d = {}
    def dfs(node, parent, depth):
        if not node:
            return 
        if node.val == x or node.val == y:
            d[node.val] = {'depth': depth, 'parent': parent}
        dfs(node.left, node.val, depth+1)
        dfs(node.right, node.val, depth+1)
    dfs(root, None, 0)
    return d[x]['depth'] == d[y]['depth'] and d[x]['parent'] != d[y]['parent']        


class KthLargest(object):
    
    def __init__(self, k, nums):
        """
        :type k: int
        :type nums: List[int]
        """
        self.array = sorted(nums)
        self.K = k

    def add(self, val):
        """
        :type val: int
        :rtype: int
        """
        l = 0
        r = len(self.array) - 1
        if val > self.array[-1]:
            self.array.append(val)
        elif val < self.array[0]:
            self.array = [val]+self.array
        else:
            while l+1 < r:
                mid = (l+r)//2
                if self.array[mid] == val:
                    self.array = self.array[:mid+1] + [val] + self.array[mid+1:]
                    print(self.array)
                    return self.array[len(self.array)-self.K]
                elif self.array[mid] < val:
                    l = mid
                else:
                    r = mid
                
            self.array = self.array[:l+1] + [val] + self.array[r:]
            print(self.array)
        return self.array[len(self.array)-self.K]
        
def closestValue(root, target):
    if not root:
        return None
    diff = [sys.maxsize]
    result = [None]
    def preOrder(node):
        if not node:
            return
        if abs(target - node.val) < diff[0]:
            diff[0] = abs(target-node.val)
            result[0] = node.val
        if target < node.val:
            preOrder(node.left)
        if target > node.val:
            preOrder(node.right)
    preOrder(root)
    return result[0]

def isMirror(p, q):
    if (not p and not q):
        return True
    if (not p or not q):
        return False
    else:
        return p.val == q.val and isMirror(p.left, q.right) and isMirror(p.right, q.left)

def isSymmetric(root):
    if root:
        return isMirror(root, root)

def isBalance(root):
    if not root:
        return True

    def postOrder(node):
        if not node:
            return True, -1
        leftBalanced, lh = postOrder(node.left)
        if not leftBalanced:
            return False, 0
        rightBalanced, rh = postOrder(node.right)
        if not rightBalanced:
            return False, 0
        return abs(lh-rh) < 2, 1+max(lh, rh)
    return postOrder(root)[0]

def getHeight(root):
    if not root:
        return -1 
    return 1+max(getHeight(root.left), getHeight(root.right))

def isBalanceTopDown(root):
    if not root:
        return True
    lh = getHeight(root.left)
    rh = getHeight(root.right)
    return abs(lh-rh) > 2 and isBalanceTopDown(root.left) and isBalanceTopDown(root.right)

def findMode(root):
    if not root:
        return None
    d = defaultdict(int)
    def dfs(node):
        if not node:
            return 
        d[node.val]+=1
        dfs(node.left)
        dfs(node.right)
    
    dfs(root)
    mx = max(d.values())
    return [k for k,v in d.items() if v==mx]    

def isSubTree(s, t):
    def isSame(p, q):
        if not p and not q:
            return True
        if not p or not q:
            return False 
        if p.val == q.val and isSame(p.left, q.left) and isSame(p.right, q.right):
            return True
    if not s:
        return False
    if isSame(s,t):
        return True
    return isSubTree(s.left, t) or isSubTree(s.right, t)

def hasPathSum(root, target):
    if not root:
        return False
    result = []
    def dfs(node, path):
        if not node.left and not node.right:
            print(path)
            if sum(path) == target:
                result.append(path)
                return
            return
        if node.left:
            dfs(node.left, path + [node.left.val])
        if node.right:
            dfs(node.right, path + [node.right.val])

    dfs(root, [root.val])
    return len(result[0])

def isleafNode(root):
    return (not root.left and not root.right)

def hasPathSum(root, summ):
    if not root:
        return False
    summ -= root.val
    if isleafNode(root):
        return summ == 0
    return hasPathSum(root.left, summ) or hasPathSum(root.right, summ)

def minimumDepth(root):
    if not root:
        return 0
    d = deque()
    d.append(root)
    level = 1
    while len(d):
        l = len(d)
        for i in range(l):
            node = d.popleft()
            if isleafNode(node):
                return level
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
        level = level+1
    




arr = [3,9,20,None,None,15,7]
root = None
root = createTree(root, arr, 0, len(arr) )

print(minimumDepth(root))

print(hasPathSum(root, 22))

print(findMode(root))
print(closestValue(root, 3.42))

print(sumOfLeftLeaves(root))
print(isCousins(root, 4, 5))

findTilt(root)

rootToLeafPath(root)

print(getMinimumDifference(root))


arr = ["1",'2','3',None, '4']
root = None
root = createTree(root, arr, 0, len(arr) )
print(tree2str(root))

print(findTarget(root, 4))

print("\ninOrderTraversal:")
inOrderTraversal(root)
print("\npreOrderTraversal")
preOrderTraversal(root)
print("\npostOrderTraversal")
postOrderTraversal(root)
print("\nlevelorderTraversal")
levelOrderTraversal(root)
print("\nLevel By Level tree:")
printTree(root)
print("\nAverage of all levels")
print(averageOfLevels(root))

print("\nTree is Unival:")
print(isUnivalTree(root))
print("\nLonely nodes:")
print(getLonelyNodes(root))
print("\nSum of all Paths:")
sumOfRootToLeaf(root)
print("Depth of Binary tree: ")
print(depthOfBinaryTree(root))
printTree(invertTree(root))
print("Sum of all paths binary:")
print(sumRootToLeafBinary(root))
print("Increasing Order tree:")
printTree(increasingBST(root))
print("\n-----------")
arr1 = [1,2,3]
root1 = None
root1 = createTree(root1, arr1, 0, len(arr1) )
arr2 = [2,2,3]
root2 = None
root2 = createTree(root2, arr2, 0, len(arr2) )


print(leafSimilar(root1, root2))

# Your KthLargest object will be instantiated and called as such:
obj = KthLargest(3, [4, 5, 8, 2])
param_1 = obj.add(3)
print(param_1)
param_1 = obj.add(5)
print(param_1)
param_1 = obj.add(10)
print(param_1)
param_1 = obj.add(9)
print(param_1)
param_1 = obj.add(4)
print(param_1)

s = []
heapq.heappush(s, 1)

li = [1,6,3,4,8,2,9, 10]
heapq.heapify(li)
print(li)
while len(li)>0:
    print(heapq.heappop(li))