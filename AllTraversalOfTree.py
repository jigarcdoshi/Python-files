from collections import deque,Counter,defaultdict
from queue import Queue
from turtle import right

from Amazon import TreeNode, levelOrderTraversal2

class Node(object):
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        # self.next = next

def createTree(root, n, i, arr):
    if i < n:
        if arr[i] != None:
            root = Node(arr[i])
            root.left = createTree(root.left, n, 2*i+1, arr)
            root.right = createTree(root.right, n, 2*i+2, arr)
    return root

def preOrderTraversal(root):
    if not root:
        return
    print(root.val, end=" ")
    preOrderTraversal(root.left)
    preOrderTraversal(root.right)

def iterativePreorderTraversal(root):
    if not root:
        return 
    s = []
    val = []
    k=0
    s.append(root)
    val.append(root.val)
    while len(s):
        root = s.pop()
        k=val.pop()
        print(root.val, end=" ")
        if root.right != None:
            s.append(root.right)
            val.append(root.right.val)
        if root.left != None:
            s.append(root.left)
            val.append(root.left.val)

def inOrderTraversal(root):
    if not root:
        return 
    inOrderTraversal(root.left)
    print(root.val, end=" ")
    inOrderTraversal(root.right)

def iterativeInOrderTraversal(root):
    if root == None:
        return 
    s=[]
    while True:
        if root:
            s.append(root)
            root = root.left
        else:
            if not len(s):
                break
            root = s.pop()
            print(root.val, end=" ")
            root = root.right           

def postOrderTraversal(root):
    if not root:
        return 
    postOrderTraversal(root.left)
    postOrderTraversal(root.right)
    print(root.val, end=" ")

def iterativePostOrderTraversal(root):
    if not root:
        return 
    s1=[]
    s2=[]
    k=[]
    s1.append(root)
    k.append(root.val)
    while len(s1):
        root = s1.pop()
        s2.append(root)
        if root.left != None:
            s1.append(root.left)
        if root.right != None:
            s1.append(root.right)
    while len(s2):
        root = s2.pop()
        print(root.val, end=" ")

def levelorderTraversal(root):
    if not root:
        return
    d=deque()
    d1=deque()
    d.append(root)
    d1.append(root.val)
    while len(d):
        temp = d.popleft()
        d1.popleft()
        print(temp.val, end=" ")
        if temp.left:
            d.append(temp.left)
            d1.append(temp.left.val)
        if temp.right:
            d.append(temp.right)
            d1.append(temp.right.val)

def zigzaglevelorderTraversal(root):
    if not root:
        return
    d=deque()
    output = []
    d.append(root)
    level = 0
    while len(d):
        l = len(d)
        p = [] 
        for i in range(l):
            temp = d.popleft()
            p.append(temp.val)
            if temp.left:
                d.append(temp.left)
            if temp.right:
                d.append(temp.right)
        if level % 2:
            p.reverse()
        output.append(p)    
        level+=1
    return output

def levelorderbottom(root):
    if not root:
        return
    d=deque()
    output = []
    d.append(root)
    while len(d):
        l = len(d)
        p = [] 
        for i in range(l):
            temp = d.popleft()
            p.append(temp.val)
            if temp.left:
                d.append(temp.left)
            if temp.right:
                d.append(temp.right)
        output.append(p)
    output.reverse()
    return output

def minDepth(root):
    if not root:
        return 0
    d=deque()
    d.append(root)
    level = 1
    while len(d):
        l = len(d)
        p = [] 
        for i in range(l):
            temp = d.popleft()
            if temp.left == None  and temp.right == None:
                return level
            if temp.left:
                d.append(temp.left)
            if temp.right:
                d.append(temp.right)
        level = level+1 

def isCousins(root, x, y):
    if not root:
        return False
    d = deque()
    d.append(root)
    parentx = {"val": None, "level": None}
    parenty = {"val": None, "level": None}
    level = 1
    while len(d):
        l = len(d)
        for i in range(l):
            temp = d.popleft()
            if temp.left:
                d.append(temp.left)
                if temp.left.val == x:
                    parentx["val"] = temp.val
                    parentx["level"] = level
                if temp.left.val == y:
                    parenty["val"] = temp.val
                    parenty["level"] = level
            if temp.right:
                d.append(temp.right)
                if temp.right.val == x:
                    parentx["val"] = temp.val
                    parentx["level"] = level
                if temp.right.val == y:
                    parenty["val"] = temp.val
                    parenty["level"] = level
            if parentx["val"] != parenty["val"] and parentx["level"] == parenty["level"]:
                return True
        level = level+1       
    return False

def binarytreepaths(root):
    if not root:
        return []
    paths=[]
    def helper(root, path):
        if not root:
            return
        if not root.left and not root.right:
            paths.append(path)
            return
        if root.left:
            helper(root.left, path+[root.left.val])
        if root.right:
            helper(root.right, path+[root.right.val])
    
    helper(root, [root.val])
    res = []
    for path in paths:
        s = ""
        for i in path:
            s = s+ str(i)+ "->"
        res.append(s[:len(s)-2])
    return res
        
def pathSum(root, summ):
    paths = []
    if not root:
        return paths
    def helper(root, path):
        if not root:
            return 
        if not root.left and not root.right:
            print(path)
            if sum(path) == summ:
                paths.append(path)
            return
        if root.left: 
            helper(root.left, path+[root.left.val])
        if root.right:
            helper(root.right, path+[root.right.val])

    helper(root, [root.val])
    return (len(paths) >= 1)

def sumNumbers(root):
    if not root: 
        return 0
    def dfs(root, val):
        if not root:
            return 0
        val = val*10 + root.val
        if not (root.left or root.right):
            return val
        return dfs(root.left, val) + dfs(root.right, val)

    return dfs(root, 0)

def smallestFromLeaf(root):
    paths = []
    maxlen = 10000000000000
    if not root:
        return ""
    def helper(root, path):
        if not root:
            return 
        if not root.left and not root.right:
            s, temp = "", 0
            print(path)
            if len(path) < maxlen:
                paths.append(path)
                maxlen = len(path)
            else:
                i = (len(path)-1)
                while i >=0:
                    if path[i] < paths[0][i]:
                        paths.path
                        break
            return
        if root.left: 
            helper(root.left, path+[root.left.val])
        if root.right:
            helper(root.right, path+[root.right.val])

    helper(root, [root.val])
    s=""
    for i in reversed(paths):
        s=s+chr(97+i)
    return s

import sys


res = -sys.maxsize+1
def maxpathsum(root):
    if not root:
        return 0
    left = maxpathsum(root.left)
    right = maxpathsum(root.right)
    max_value = max(left+root.val, right+root.val, root.val)
    max_top = max(max_value, left+right+root.val)
    res = max(res, max_top)
    return max_value

def countNodes(root):
    if not root:
        return 0
    hl = hr = 0
    lnode = rnode = root
    while lnode:
        hl +=1
        lnode = lnode.left
    while rnode:
        hr +=1
        rnode = rnode.right
    if hl == hr:
        return pow(2,hr)-1     
    return countNodes(root.left)+countNodes(root.right)+1

def flatten(root):
    if not root:
        return 
    p = []
    def helper(root):
        if not root:
            return
        p.append(root)    
        helper(root.left)
        helper(root.right)
    helper(root)
    for i in range(len(p)-1):
        if p[i] and p[i+1]:
            p[i].right = p[i+1]
            p[i].left = None
    return p[0]

def invertTree(root):
    if not root:
        return None
    def helper(root):
        if not root:
            return 
        temp = root.right
        root.right = root.left
        root.left = temp    
        helper(root.left)
        helper(root.right)
    helper(root)
    return root    

def lowestCommonAncestorBST(root, p, q):
    if not root:
        return
    while True:
        if p <= root.val <= q:
            return root.val
        if root.val < p and root.val < q:
            root = root.right
        elif root.val > p and root.val > q:
            root = root.left
    
def lowestCommonAncestorBinaryTree(root, p, q):
    if not root:
        return None
    if root.val == p or root.val == q:
        return root.val
    left = lowestCommonAncestorBinaryTree(root.left, p, q)
    right = lowestCommonAncestorBinaryTree(root.right, p, q)
    if left != None and right != None:
        return root.val
    if left == None and right == None:
        return None
    return left if left != None else right

def LCABinaryTree(root, p, q):
    if not root:
        return None
    if root.val == p or root.val == q:
        return root.val
    left  = self.LCABinaryTree(root.left, p, q)
    right = self.LCABinaryTree(root.right, p ,q)
    if left == None and right == None:
        return None
    if left != None and right != None:
        return root.val
    # return (left != None ? left : right)

def depthofallNodes(root):
    print("")
    if not root:
        return None
    depths = []
    nodes = []
    def depthHelper(root, currentdepth):
        if not root:
            return
        else:
            nodes.append(root.val)
            depths.append(currentdepth)
            if root.left:
                depthHelper(root.left, currentdepth+1)
                nodes.append(root.val)
                depths.append(currentdepth)
            if root.right:
                depthHelper(root.right, currentdepth+1)
                nodes.append(root.val)
                depths.append(currentdepth)

    depthHelper(root, 0)    
    print(depths)
    print(nodes)

def sumOfLeftLeaves(root):
    if not root:
        return 0
    summ = [0]
    def dfs_helper(root, isLeft):
        if not root:
            return 
        if isLeft and not root.left and not root.right:
            summ[0] += root.val            
        dfs_helper(root.left, True)
        dfs_helper(root.right, False)
    
    dfs_helper(root, False)
    return summ[0]
    
def sumRootToLeaf(root):
    if not root:
        return
    paths = []
    summ = [0]
    def dfs_helper(root, path):
        if not root:
            return
        if not root.left and not root.right:
            summ[0] += int("".join(path),2)
            paths.append(path)
            return 
        dfs_helper(root.left, path+[str(root.left.val)])
        dfs_helper(root.right, path+[str(root.right.val)])
    dfs_helper(root, [str(root.val)])
    # print(summ[0])
    return summ[0]

def pathSum(root, summ):
    cnt = [0]
    def dfs(root, start, s):
        if not root:
            return
        s -= root.val
        # print(root.val, end=",")
        if s==0:
            cnt[0]+=1
        dfs(root.left,False, s)
        dfs(root.right,False, s)
        if start: 
            dfs(root.left,True,summ)
            dfs(root.right,True,summ)
    
    dfs(root, True, summ)
    # print("\n")
    return cnt[0]

def deleteNodeBST(root, k):
    if not root:
        return
    curr = root
    prev = root
    leftChild = False
    while curr:
        if curr.val == k:
            break
        elif curr.val > k:
            prev = curr
            leftChild = True
            curr = curr.left
        else:
            prev = curr
            leftChild = False 
            curr = curr.right

    if not curr:
        print("Element not present in BST ")
        return 

    def delete_helper(root, node, prev, leftChild):
        if node.left == None and node.right == None:
            if leftChild:
                prev.left = None
            else:
                prev.right = None
            del node
            return root
        elif node.left == None and node.right != None:
            if leftChild:
                prev.left = node.right
            else:
                prev.right = node.right
            del node
            return root
        elif node.left != None and node.right == None:
            if leftChild:
                prev.left = node.left
            else:
                prev.right = node.left
            del node
            return root
        else:
            curr = node.right
            prev2 = curr
            while curr.left:
                prev2 = curr
                curr = curr.left
            temp = Node(curr.val)
            if leftChild:
                prev.left = temp 
            else:
                prev.right = temp
            temp.left = node.left
            temp.right = node.right
            del node
            return delete_helper(root, curr, prev2, True)

    
    root = delete_helper(root, curr, prev, leftChild)
    return root

def largestValue(root):
    if not root:
        return []
    d = deque()
    d.append(root)
    result = []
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
        result.append(max(p))
    return result

def convertBST(root):
    if not root:
        return
    summ = [0]
    def inOrder(node):
        if not node:
            return
        inOrder(node.right)        
        summ[0] = summ[0] + node.val
        node.val = summ[0]
        inOrder(node.left)
    
    inOrder(root)
    return root

def printTree(root):
    if not root:
        return 
    d = deque()
    d.append(root)
    result = []
    level = 0
    while d:
        l = len(d)
        p = deque()
        for i in range(l):
            node = d.popleft()
            if node == "":
                p.append("")
                continue
            p.append(node.val)
            if node.left:
                d.append(node.left)
            else:
                d.append("")
            if node.right:
                d.append(node.right)
            else:
                d.append("")
        result.append(p)
        level+=1
    level = level - 1
    result.pop()
    print(result, level)

def findBottomLeftValue(root):
    if not root:
        return 
    maxdepth = [0]
    leftmost = [root.val]
    def dfs(root, depth):
        if not root:
            return 
        dfs(root.left, depth+1)
        if depth > maxdepth[0]:
            leftmost[0] = root.val
            maxdepth[0] = depth 
        print(root.val, end=" ")
        print(f"depth = {depth}\n" )
        dfs(root.right, depth+1)
    dfs(root, 0)
    return leftmost[0]

def minimumAbsoluteDifference(root):
    if not root:
        return 
    diff = [float("inf")] 
    temp = [None] 
    def dfs(node):
        if not node:
            return 
        dfs(node.left)
        if temp[0]:
            tempdiff = node.val - temp[0]
            if tempdiff < diff[0]:
                diff[0] = tempdiff
        temp[0] = node.val
        dfs(node.right)
    dfs(root)
    return diff

def findMode(root):
    if not root:
        return []
    result = []

    def inOrder(node):
        if not node:
            return []
        inOrder(node.left)
        cnt[node.val] += 1
        inOrder(node.right)
    cnt = Counter()
    inOrder(root)
    print(result)
    
    mx = max(cnt.values() or [0])
    return [v for k,v in cnt.items() if v==mx]

def checkEqualTree(root):
    if not root:
        return

    ret = [0]
    def sumOfTree(node):
        if not node:
            return 0
        leftSubTree  = 0 
        rightSubTree = 0
        if node.left:
            leftSubTree = sumOfTree(node.left)
        if node.right:
            rightSubTree = sumOfTree(node.right)
        return node.val + leftSubTree + rightSubTree

    ret = [False]
    sumTree = [sumOfTree(root)]
    print(sumTree[0])   

    def checkDivTree(node):
        if ret[0]:
            return -1
        if not node:
            return 0
        if node.left == None and node.right == None:
            return node.val
        else:
            leftSubTree,rightSubTree = 0,0
            if node.left:
                leftSubTree = checkDivTree(node.left)
                if leftSubTree != -1 and leftSubTree*2 == sumTree[0]:
                    ret[0] = True
            if node.right:
                rightSubTree = checkDivTree(node.right)
                if rightSubTree != -1 and rightSubTree*2 == sumTree[0]:
                    ret[0] = True
            node.val = (node.val + leftSubTree + rightSubTree)
            return node.val
        
    
    checkDivTree(root)
    return ret[0]

def height(node):
    if not node:
        return 0
    else:
        return max( height(node.left), height(node.right)) + 1

def diameter(root):
    if not root:
        return 0
    lheight = height(root.left)
    rheight = height(root.right)
    ldiameter = diameter(root.left)
    rdiameter = diameter(root.right)

    return (max(lheight+rheight+1, max(ldiameter, rdiameter)) )

def sumEvenGrandparent(root):
    if not root:
        return
    d = deque()
    d.append(root)
    summ = 0
    while d:
        l = len(d)
        p = []
        for i in range(l):
            node = d.popleft()
            p.append(node.val)
            if node.val % 2 == 0:
                if node.left and node.left.left:
                    summ+=node.left.left.val
                if node.left and node.left.right:
                    summ+=node.left.right.val
                if node.right and node.right.left:
                    summ+=node.right.left.val
                if node.right and node.right.right:
                    summ+=node.right.right.val
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
        # print(p)
    return summ
    
def printGrandParents(root):

    def helper(root, parent, grandParent):
        if not root:
            return 
        if not grandParent:
            print(f"{root.val}->None")
        else:
            print(f"{root.val} -> {grandParent.val}")
        if root.left:
            helper(root.left, root, parent)
        if root.right:
            helper(root.right, root, parent)

    helper(root, None, None)
    return  

def longestZigZag(root):
    if not root:
        return
    def helper(node, lr, cnt):
        if not node:
            return None
        print(node.val)
        if lr:
            helper(node.left, 0, cnt+1)
            helper(node.right, 1, 1)
        else:
            helper(node.left, 0, 1)
            helper(node.right, 1, cnt+1)
        if cnt > longest[0]:
            longest[0] = cnt
        
    longest = [0]        
    helper(root, 0, 0)
    return longest[0]

def upsideDownBinaryTree(root):
    if not root or (not root.left and not root.right):
        return root
    flippedroot = upsideDownBinaryTree(root.left)
    root.left.left = root.right
    root.left.right = root
    root.left = root.right = None
    
    return flippedroot

def flipEquivalent(root1, root2):
    if not root1 or not root2:
        return
    d1 = deque()
    d2 = deque()
    d1.append(root1)
    d2.append(root2)
    while d1 or d2:
        l1 = len(d1)
        l2 = len(d2)
        if l1 != l2:
            return False
        for i in range(l1):
            node1 = d1.popleft()
            node2 = d2.popleft()
            if node1.val != node2.val:
                return False
            if node1.left:
                d1.append(node1.left)
                if node2.left and node1.left.val == node2.left.val:
                    d2.append(node2.left)
                elif node2.right and node1.left.val == node2.right.val:
                    d2.append(node2.right)
                else:
                    return False
            if node1.right:
                d1.append(node1.right)
                if node2.right and node1.right.val == node2.right.val:
                    d2.append(node2.right)
                elif node2.left and node1.right.val == node2.left.val:
                    d2.append(node2.left)
                else:
                    return False
    return True

def searchBST(root, val):
    if not root:
        return None
    curr = root
    while curr:
        if curr.val == val:
            return curr
        elif curr.val > val:
            curr = curr.left
        else:
            curr = curr.right
    return None

def insertIntoBST(root, val):
    temp = Node(val)
    if not root:
        root = temp
        return root
    curr = prev = root
    addtoleft = False
    while curr:
        prev = curr
        if curr.val > val:
            curr = curr.left
            addtoleft = True
        else:
            curr = curr.right
            addtoleft = False
    if addtoleft:
        prev.left = temp
    else:
        prev.right = temp 
    return root
    
def isCompleteTree(root):
    if not root:
        return True
    d = deque()
    d.append(root)
    nums = []
    while d:
        l = len(d)
        for i in range(l):
            node = d.popleft()
            if not node:
                nums.append(float("inf"))
                continue
            nums.append(node.val)
            d.append(node.left)
            d.append(node.right)
    for i in range(len(nums)-1):
        if nums[i] > nums[i+1]:
            return False
    return True

def deepestLeavesSum(root):
    if not root:
        return 0

    def depthTree(node):
        if not node:
            return 0
        return max(depthTree(node.left), depthTree(node.right)) + 1
    
    dp = depthTree(root)
    print(dp)
    d = deque([root])
    currDepth = 1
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
        if currDepth == dp:
            return sum(p)
        currDepth+=1
    return 0

def rangeSumBST(root, L, R):
    if not root:
        return 0
    summ = [0]
    def dfs(node):
        if not node:
            return
        dfs(node.left)
        if L <= node.val <= R:
            summ[0]+=node.val
        dfs(node.right)
    dfs(root)
    return summ[0]

def findClosestLeaf(root, k):
    if not root:
        return 0
    d = deque([root])
    while d:
        l = len(d)
        for i in range(l):
            node = d.popleft()
            if node.left == node.right:
                return node.val
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
    return 0
        
def distanceK(root, target, K):
    if not root:
        return 0
    d = deque([root])
    adjList = defaultdict(list)
    while d:
        l = len(d)
        for i in range(l):
            node = d.popleft()
            if node.val not in adjList:
                adjList[node.val] = []
            if node.left:
                adjList[node.val].append(node.left.val)
                adjList[node.left.val].append(node.val)
                d.append(node.left)
            if node.right:
                adjList[node.val].append(node.right.val)
                adjList[node.right.val].append(node.val)
                d.append(node.right)
    print(adjList)

    def dfs(node, depth):
        if node in visited:
            return
        visited.append(node)
        if depth == K:
            res.append(node)
            return 
        for j in adjList[node]:
            if j not in visited:
                dfs(j, depth+1)

    visited = []
    res = []
    visited.append(target) 
    for i in adjList[target]:
        if i not in visited:
            dfs(i,1)
    return res

def countNodes(root):
    if not root:
        return 0
    res = []
    def dfs(node):
        if not node:
            return
        res.append(node.val)
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    print(res)
    return len(res)

def countSumOfLeftAndRightSubtrees(root):
    if not root:
        return 0
    
    leftSum = countSumOfLeftAndRightSubtrees(root.left)
    rightSum = countSumOfLeftAndRightSubtrees(root.right)
    print(root.val, leftSum, rightSum)
    return root.val + leftSum + rightSum
    
def printLeftAndRightSubtreesAtEachNode(root):
    if not root:
        return []
    
    leftTree = printLeftAndRightSubtreesAtEachNode(root.left)
    rightTree = printLeftAndRightSubtreesAtEachNode(root.right)
    print(root.val, leftTree, rightTree)
    return [root.val] + leftTree+ rightTree
    
def uniValue(root):
    res = [0]
    def helper(node):
        if not node:
            return None
        left = -1
        right = -1
        if node.left:
            left = helper(node.left)
        if node.right:
            right = helper(node.right)
        if (right == -1 and node.val == left) or (left == -1 and node.val == right) or (left == -1 and right == -1):
            res[0]+=1
            return node.val 
        else:
            return None

    helper(root)
    return res[0]

def findTilt(root):
    if not root:
        return 0 
    tilt = [0]
    def postOrderT(node):
        if not node:
            return 0
        leftSum = postOrderT(node.left)
        rightSum = postOrderT(node.right)
        tilt[0] += abs(leftSum-rightSum)
        return node.val+leftSum+rightSum

    postOrderT(root)
    return tilt[0]

def addOneRow(root, v, d):
    if d == 0:
        temp = Node(v)
        temp.left = root
        root = temp 
        return temp
    dq = deque()
    dq.append(root)
    depth = 1
    while len(dq):
        l = len(dq)
        p = []
        for i in range(l):
            curr = dq.popleft()
            p.append(curr.val)
            if depth == d-1 and not curr.left and not curr.right:
                temp1 = Node(v)
                curr.left = temp1 
                temp2 = Node(v)
                curr.right = temp2
                continue 
            if curr.left:
                if depth == d-1:
                    temp = Node(v)
                    temp.left = curr.left
                    curr.left = temp
                dq.append(curr.left)
            if curr.right:
                if depth == d-1:
                    temp = Node(v)
                    temp.right = curr.right
                    curr.right = temp
                dq.append(curr.right)
        # print(p, depth)
        depth+=1
        if depth == d:
            break
    
    return root

def tree2str(root):
    if not root:
        return ""
    res = []
    def preOrder(node):
        if not node:
            return
        res.append( str(node.val) )
        if not node.left and node.right:
                res.append('()')
        res.append("(")
        preOrder(node.left)
        if res[-1] == "(":
            res.pop()
        else:
            res.append(")")
        res.append("(")
        preOrder(node.right)
        if res[-1] == "(":
            res.pop()
        else:
            res.append(")")
    
    preOrder(root)
    print("".join(res))

def str2tree(s):
    root = None
    if not len(s):
        return root
    i = 0
    d = deque()
    while i < len(s):
        if s[i] == "-" or s[i].isdigit():
            curr, j = "", i
            while s[j] == "-" or s[j].isdigit():
                curr = curr+s[j] 
                j+=1
            num = int(curr)
            i=j
            currNode = Node(num)
            if not root:
                root = currNode
                d.append(currNode)
            else:
                node = d.pop()
                if not hasleft:
                    node.left = currNode
                else:
                    node.right = currNode
                d.append(node)
                d.append(currNode)  

        if s[i] == "(":
            node = d.pop()
            if not node.left:
                hasleft = False
            else:
                hasleft = True
            d.append(node)
        
        if s[i] == ")":
            d.pop()
        i+=1
        
    return root

def duplicateSubTree(root):
    res = []
    if not root:
        return res
    d1 = defaultdict(list)
    def preOrder(node):
        if not node:
            return "x"
        left = preOrder(node.left)
        right = preOrder(node.right)
        temp = str(node.val) +"L" + left + "R"+ right
        d1[temp].append(node)
        return temp

    preOrder(root)
    for i in d1:
        if len(d1[i]) > 1:
            res.append(d1[i][0])
    return res 

def verticalOrderTraversal(root):
    res = []
    if not root:
        return res
    d = defaultdict(list)
    def dfs(node, pos):
        if not node:
            return
        d[pos].append(node.data)
        dfs(node.left, pos-1)
        dfs(node.right, pos+1)

    dfs(root, 0)
    for i in sorted(d.keys()):
        res.append(d[i])

    return res 

def maxProduct(root):
    if not root:
        return 0
    sumOfTree = 0
    def dfs(node):
        if not node:
            return 0
        return node.val +dfs(node.left) + dfs(node.right)
    sumOfTree = dfs(root)
    # print(sumOfTree)

    maxProduct= [0] 
    def postOrder(node):
        if not node:
            return 0
        else:
            l = postOrder(node.left)
            r = postOrder(node.right)
            maxProduct[0] = max(maxProduct[0], ((sumOfTree-l) * l), ((sumOfTree-r)* r ) )
            # print(node.val , l , r)
            return node.val + l + r
    postOrder(root)
    return(maxProduct[0]) 

def printAllPathsFromRoot(root):
    if not root:
        return
    
    def dfs(node, path):
        if node.left == None and node.right == None:
            print(path)
            return
        if node.left: 
            dfs(node.left, path+[node.left.val])
        if node.right:
            dfs(node.right, path+[node.right.val])

    dfs(root,[root.val])


def printAllPaths(root):
    if not root:
        return 
    
    def dfs(node, currPath):
        if node.left == None and node.right == None:
            print(currPath)
            return 
        if node.left:
            dfs(node.left, currPath+[node.left.val])
        if node.right:
            dfs(node.right, currPath+[node.right.val])

    dfs(root, [root.val])

def printRootToNodePath(root, target):
    if not root:
        return 

    if root.val == target:
        return [root]

    def inorder(node, path):
        if not node:
            return 
        if node.val == target:
            print(path)
            return 
        if node.left:
            inorder(node.left, path+[node.left.val])
        if node.right:
            inorder(node.right, path+[node.right.val])

    inorder(root, [root.val])


def checkTwoTreesIdentical(root1, root2):

    def isIdenticalHelper(node1, node2):
        if node1 is None and node2 is None:
            return True 
        if node1 and not node2:
            return False 
        if node2 and not node1:
            return False
        return node1.val == node2.val and isIdenticalHelper(node1.left, node2.left) and isIdenticalHelper(node1.right, node2.right)

    return isIdenticalHelper(root1, root2)


def zigZagTraversal(root):
    if not root:
        return []
    all_levels = []
    q = deque()
    q.append(root)
    level = 0
    while len(q):
        curr_level = []
        for _ in range(len(q)):
            node = q.popleft()
            curr_level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        if level%2 == 0:
            all_levels.append(curr_level)
        else:
            all_levels.append(curr_level[::-1])
        level+=1 
    
    return all_levels 

def BoundaryTraversal(root):

    allLeafNodes = [] 
    def getAllLeafNodes(node):
        if not node:
            return 
        if node.left is None and node.right is None:
            allLeafNodes.append(node.val)
            return 
        getAllLeafNodes(node.left)
        getAllLeafNodes(node.right)

    leftView = []
    def getLeftView(node):
        if not node:
            return 
        if node.left is None and node.right is None:
            return 
        leftView.append(node.val)
        if node.left:
            getLeftView(node.left)
        else:
            getLeftView(node.right)

    rightView = []
    def getRightView(node):
        if not node:
            return 
        if node.left is None and node.right is None:
            return 
        rightView.append(node.val)
        if node.right:
            getRightView(node.right)
        else:
            getRightView(node.left)
 
    getAllLeafNodes(root)
    getLeftView(root)
    getRightView(root)
    rightView = rightView[::-1]
    rightView.pop()

    
    print(leftView)
    print(allLeafNodes)
    print(rightView)    


def verticalOrderTraversal(root):
    if not root:
        return 
    d = defaultdict(list)

    def inorder(node, val, level):
        if not node:
            return
        d[val].append((level,node.val))
        d[val] = sorted(d[val])
        inorder(node.left, val-1, level+1)
        inorder(node.right, val+1, level+1)

    inorder(root, 0, 0)
    for verticalLevel in sorted(d.keys()):
        for _, val in d[verticalLevel]:
            print(val, end=" ")
        print("\n")

def topViewOfTree(root):
    if not root:
        return 
    d = defaultdict(int)
    def preorder(node, vlevel, hlevel):
        if not node:
            return
        if vlevel not in d or hlevel < d[vlevel][0]:
            d[vlevel] = (hlevel, node.val)
        preorder(node.left, vlevel-1, hlevel+1)
        preorder(node.right, vlevel+1, hlevel+1)
    preorder(root, 0, 0)
    for level in sorted(d.keys()):
        print(f'{level} -> { d[level]}', end="\n" )

def bottomViewOftree(root):
    if not root:
        return 
    
    d = defaultdict(int)
    def preorder(node, vlevel, hlevel):
        if not node:
            return 
        if vlevel not in d:
            d[vlevel] = (hlevel, node.val)
        else:
            if hlevel > d[vlevel][0]:
                d[vlevel] = (hlevel, node.val)
        preorder(node.left, vlevel-1, hlevel+1)
        preorder(node.right, vlevel+1, hlevel+1)

    preorder(root, 0, 0)
    for vlevel in sorted(d.keys()):
        print(f'{vlevel}  ->  {d[vlevel]}')


def rightViewOfTree(root):
    
    if not root:
        return 
    
    q = deque()
    q.append(root)

    while len(q):
        currlevelNodes = []
        for _ in range(len(q)):
            node = q.popleft()
            currlevelNodes.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        print(currlevelNodes[-1])


def leftViewOfTree(root):
    
    if not root:
        return 
    
    q = deque()
    q.append(root)

    while len(q):
        currlevelNodes = []
        for _ in range(len(q)):
            node = q.popleft()
            currlevelNodes.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        print(currlevelNodes[0])


def isSymmetricalTree(root):
    if not root:
        return 
    leftroot = root.left
    rightroot = root.right
    
    def isSymmetricalHelper(root1, root2):
        if not root1 and not root2:
            return True
        if root1 and not root2:
            return False
        if root2 and not root1:
            return False 
        return root1.val == root2.val and isSymmetricalHelper(root1.left, root2.right) and isSymmetricalHelper(root1.right, root2.left)

    return isSymmetricalHelper(leftroot, rightroot)

def LCAofBinaryTree(root, p, q):
    if not root:
        return None 
    if root.val == p or root.val == q:
        return root.val 
    left = LCAofBinaryTree(root.left, p, q)
    right = LCAofBinaryTree(root.right, p, q)
    if (left == p and right == q) or (right == p and left == q):
        return root.val 
    if left == None and right == None:
        return None 
    return left if left!=None else right

def maximumWidthOfBinarytree(root):
    q = deque()
    q.append((root, 0))

    maxWidth = 0
    while len(q):
        currLevelNodes = []
        for _ in range(len(q)):
            node, idx  = q.popleft()
            currLevelNodes.append(idx)
            if node.left:
                q.append( (node.left, idx*2+1) ) 
            if node.right:
                q.append( (node.right, idx*2+2) )
        if len(currLevelNodes) == 1:
            maxWidth = max(maxWidth, 1)
        else:
            maxWidth = max( maxWidth, (currLevelNodes[-1]-currLevelNodes[0]+1) )

    return maxWidth


def childrenSumProperty(root):
    if not root:
        return

    def preOrderTraversal(node):
        if not node: 
            return
        left = 0 
        right = 0
        if node.left:
            left = node.left.val
        if node.right:
            right = node.right.val 
        if left+right > node.val:
            node.val = left+right
        else:
            if node.left:
                node.left.val = node.val
            if node.right:
                node.right.val = node.val
        
        preOrderTraversal(node.left)
        preOrderTraversal(node.right)

        total = 0
        if node.left or node.right:
            if node.left: 
                total += node.left.val
            if node.right:
                total += node.right.val
            node.val = total 


    preOrderTraversal(root)
    return root

#          3 
#     5        1 
#  6     2   0    8 
#     7    4 

# create an adjList 
# adjList : 
#  { 
#      3: 5, 1, 
#      1: 3, 
#      5: 3, 6, 2
#      6: 5,
#      2: 5,
#  }
#BFS from node 5 -> hitting upto 2 adjacents which are not 5

def nodesAtDistanceK(root, val):

    d = defaultdict( list )
    q = deque()
    q.append( root )

    while len(q):
        for _ in range(len(q)):
            node = q.popleft()
            if node.left: 
                d[node.val].append(node.left.val)
                d[node.left.val].append(node.val)
                q.append(node.left)
            if node.right:
                d[node.val].append( node.right.val )
                d[node.right.val].append(node.val)
                q.append(node.right)

    print(d)

    q.append(val)
    visited = set()
    level = -1 
    while len(q):
        for _ in range(len(q)):
            node = q.popleft()
            visited.add(node)
            for neighbors in d[node]:
                if neighbors not in visited:
                    q.append(neighbors)
        level+=1
        print(q)
    
    print(level)



def LevelOrderTraversal2(root):
    if not root:
        return []
    d = deque()
    d.append(root)
    output = []
    level = 0
    while d:
        n = len(d)
        p = []
        for i in range(n):
            node = d.popleft()
            p.append(node.val)
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
        output.append(p)
        level+=1
        print(level, "=>", p)
    return output

def serializeTree(root): # ->string 
    result = []
    if root == None:
        return ""
    q = deque()
    q.append(root)
    while len(q):
        for _ in range(len(q)):
            node = q.popleft()
            if node == "#":
                result.append("#")
                continue
            else:
                result.append(str(node.val) )
            if node.left: 
                q.append(node.left)
            if not node.left:
                q.append("#")
            if node.right: 
                q.append(node.right)
            if not node.right:
                q.append("#")


    return ",".join(result)

def deserialize(s):
    arr=s.split(",")
    # arr = list(s)

    print(arr)
    i = 0
    visited = set()
    d = defaultdict()
    for i in range(0, len(arr)):
        node = None
        if arr[i] != "#":
            if i not in d: 
                node = TreeNode(arr[i])
                d[i] = node
            else:
                node = d[i]
            leftIdx = 2*i+1
            rightIdx = 2*i+2
            if leftIdx < len(arr):
                node.left = None if arr[2*i+1] == "#" else TreeNode(arr[leftIdx])
                d[leftIdx] = node.left
            if rightIdx < len(arr):
                node.right = None if arr[2*i+2] == "#" else TreeNode(arr[rightIdx])
                d[rightIdx] = node.right

    return d[0]


def serializeTree2(root):
    if not root:
        return None 
    

    def serialize_helper(node, s):
        if not node:
            s+="None,"
        else:
            s += str(node.val)+","
            s = serialize_helper(node.left, s)
            s = serialize_helper(node.right, s)
        return s

    return serialize_helper(root, "")


def deserializeTree2(arr):
    arr = arr.split(",")
    if not len(arr):
        return None 
    
    def deserialize_helper(arr):
        if arr[0] == "None":
            arr.pop(0)
            return None 
        else:
            node = TreeNode(int(arr[0]))
            arr.pop(0)
            node.left = deserialize_helper(arr)
            node.right = deserialize_helper(arr)
        return node

    return deserialize_helper(arr)

def searchBST(root, target):
    if not root:
        return None 
    
    def helper(node, target):
        if not node:
            return False
        if node.val == target:
            return True
        if node.val < target: 
            return helper(node.right, target)
        else:
            return helper(node.left, target)

    return helper(root, target)


def findCeilBST(root, target):
    if not root: 
        return None
    minVal = [float("inf")]
    def helper(node, target):
        if not node:
            return 
        if target < node.val:
           minVal[0] = min( minVal[0], node.val)
           helper(node.left, target)
        else:
            helper(node.right, target)

    helper(root, target)
    return minVal[0]

def findKthSmallestElement(root, k):
    if not root:
        return False
    arr = [0]*2 
    def inorder(node):
        if not node:
            return 
        inorder(node.left)
        if arr[0] == k-1:
            arr[0] = k
            arr[1] = node.val
            return
        else:
            arr[0] += 1             
        inorder(node.right)
    inorder(root)
    print(arr)
    return arr[1]

def isBst(root):
    if not root:
        return False
    prevVal = [float("-inf")]
    result = [True]    
    def inOrder(node):
        if not node:
            return 
        inOrder(node.left)
        if node.val < prevVal[0]:
            result[0] = False
        print(node.val)
        prevVal[0] = node.val
        inOrder(node.right)
    
    inOrder(root)

    return result[0]

def isBST2(root):
    

    def preOrder(node, leftMin, rightMax):
        if not node:
            return True
        if not( leftMin <= node.val <= rightMax):
            return False
        left = preOrder(node.left, leftMin, node.val)
        right= preOrder(node.right, node.val, rightMax)
        return left and right
        
    return preOrder(root, float("-inf"), float("inf"))


class BSTIterator(object):
    def __init__(self, root):
        self.root = root
        self.curr = root
        self.stack = []


    def next(self):
        if not self.hasnext():
            return None
        curr = self.curr
        while curr.left:
            self.stack.append(curr)
            curr = curr.left
        top = curr 
        if curr.right:
            self.curr = curr.right
        else:
            self.curr = self.stack[-1]
        return top
    
    def hasnext(self):
        return True 





arr = [1, 2, 3, 4, 5, 8, 9, 6, None, None, None, None, None, None, 10 ]
arr = [3,5,1,6,2,0,8,None, None, 7, 4]
arr = [1,2,3,4,None,5,6,None,7]
arr = [10, 5, 15, 2, 7, 12,17,None, None, 6]
arr = [10, 5, 13,3,4,11,15,2,4,None, 9]
# arr = [1,2,3,4,5,8,9,None, None, 6,7]
# arr = [1,2,2,None,3,3,None]
root = None 
n= len(arr)
root = createTree(root, n, 0, arr)
printAllPaths(root)
print("--------------------------------------------")
printRootToNodePath(root, 5)
print("--------------------------------------------")
print( zigZagTraversal(root) )
print("--------------------------------------------")
BoundaryTraversal(root)
print("--------------------------------------------")
verticalOrderTraversal(root)
print("--------------------------------------------")
topViewOfTree(root)
print("--------------------------------------------")
bottomViewOftree(root)
print("--------------------------------------------")
rightViewOfTree(root)
print("--------------------------------------------")
leftViewOfTree(root)
print("--------------------------------------------")
print( isSymmetricalTree(root) )
print("--------------------------------------------")
print(LCAofBinaryTree(root, 4, 9))
print("--------------------------------------------")
print(maximumWidthOfBinarytree(root))
print("--------------------------------------------")
# LevelOrderTraversal2(childrenSumProperty(root))
print("--------------------------------------------")
nodesAtDistanceK(root, 1)
print("---------------------------------------------")
ss = serializeTree(root)
print(ss)
# LevelOrderTraversal2( deserialize(ss))
print("---------------------------------------------")
print(searchBST(root, 6))
print("---------------------------------------------")
print(findCeilBST(root, 8))
print('----------------------------------------')
print(findKthSmallestElement(root, 3))
print(isBST2(root))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n")



def boundaryoftree(root):
    output = []
    if not root:
        return output
    leafNodes = []
    leftboundary = []
    rightboundary = []
    def getleafNodes(root):
        if not root:
            return
        if root.left:
            getleafNodes(root.left)
        if root.left == None and root.right == None:
            output.append(root.val)
        if root.right:
            getleafNodes(root.right)

    def getLeftBoundary(root):
        if not root:
            return
        if root.left:
            output.append(root.val)
            getLeftBoundary(root.left)
        elif root.right:
            output.append(root.val)
            getLeftBoundary(root.right)
    
    def getRightBoundary(root):
        if not root:
            return
        if root.right:
            getRightBoundary(root.right)
            output.append(root.val)
        elif root.left:
            getRightBoundary(root.left)
            output.append(root.val)
    
    output.append(root.val)
    getLeftBoundary(root.left)
    getleafNodes(root.left)
    getleafNodes(root.right)
    getRightBoundary(root.right)
    
    return output

def findTarget(root, k):
    if not root:
        return False
    output = [False]

    def findElement(node, val, visited):
        if not node or (node != visited and node.val == val):
            return node
        if node.val > val:
            return findElement(node.left, val, visited)
        return findElement(node.right, val, visited)
        
    def inorder(node, k):
        if not node:
            return None
        inorder(node.left, k)
        if findElement(root, k-node.val, node):
            output[0]= True
        inorder(node.right, k)             
        
    inorder(root, k)
    if output[0]:
        return True
    else:
        return False

def findTargetSum(root, k):
    d = set()
    def findSum(node, d):
        if not node:
            return False
        if k - node.val in d:
            return True 
        d.add(node.val)
        return findSum(node.left, d) or findSum(node.right, d)

    return findSum(root, d)

def mergeTwoTrees(t1, t2):
    
    
    def inOrder(node1, node2):
        if not node1 and not node2:
            return
        if node1 and not node2:
            node3 = Node(node1.val)
            node3.left = inOrder(node1.left, None)
            node3.right = inOrder(node1.right, None)
        elif not node1 and node2:
            node3 = Node(node2.val)
            node3.left = inOrder(None, node2.left)
            node3.right = inOrder(None, node2.right)
        else:
            node3 = Node(node1.val + node2.val)
            node3.left = inOrder(node1.left, node2.left)
            node3.right = inOrder(node1.right, node2.right)
        return node3

    node3 = inOrder(t1, t2)
    return node3

def AverageOfLevels(root):
    output = []
    if not root:
        return []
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
        output.append(sum(p)/len(p))
    return output

def constructMaximumBinaryTree(nums):
    def getMaxTree(arr):
        if len(arr) == 1:
            return Node(arr[0])

        if not len(arr):
            return None
        
        max_ = max(arr)
        idx = arr.index()
        root = Node(max_)

        root.left = getMaxTree(arr[:idx])
        root.right = getMaxTree(arr[idx+1:])

        return root
    
    return getMaxTree(nums)

def widthOfBinaryTree(root):
    queue = [(root, 0, 0)]
    cur_depth = left = ans = 0
    for node, depth, pos in queue:
        if node:
            queue.append((node.left, depth+1, pos*2))
            queue.append((node.right, depth+1, pos*2 + 1))
            if cur_depth != depth:
                cur_depth = depth
                left = pos
            ans = max(pos - left + 1, ans)

    return ans

def smallestFromLeaf2(root):
    if not root:
        return
    output = []

    def lexiOrder(s1, s2):
        # return -1 when s1 > s2 
        # return 1  when s2 > s1 
        # return 0 when both are equal 
        print("checking minimum of")
        print(s1, s2)
        l = max(len(s1), len(s2))
        for i in range(l):
            if i >= len(s1):
                return s1
            if i >= len(s2):
                return s2 
            if s1[i] < s2[i]:
                return s1
            elif s1[i] > s2[i]:
                return s2
        if len(s1) == len(s2):
            return s1

    minstr = [None]
    def dfs(node, path):
        if node.left == None and node.right == None:
            path = list(reversed(path))
            if minstr[0] == None:
                minstr[0] = path
            else:
                minstr[0] = lexiOrder(minstr[0], path)
            return
        if node.left:
            dfs(node.left, path+[node.left.val])
        if node.right:
            dfs(node.right, path+[node.right.val])

    dfs(root, [root.val])

    for i in minstr[0]:
        output.append(chr(97+i))
    
    return "".join(output)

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

def pruneTree(root):
    if not root:
        return

    def traversal(node):
        if not node:
            return None
        if not node.left and not node.right:
            if node.val != 1:
                return None
            else:
                return node
        node.left = traversal(node.left)
        node.right = traversal(node.right)
        if not node.left and not node.right:
            if node.val == 0:
                return None
        
        return node 


    return traversal(root)


def getMinAndMaxAtEachNode(root):
    if not root:
        return 
    maxDiff = [0]
    def traversal(root, minval, maxval):
        if not root:
            return (None, minval, maxval)
        if not root.left and not root.right:
            return (root.val, root.val, root.val)

        left, leftmin, leftmax     = traversal(root.left, minval, maxval)
        right, rightmin, rightmax  = traversal(root.right, minval, maxval)
        minval = min(root.val, leftmin, rightmin)
        maxval = max(root.val,  leftmax, rightmax)
        maxDiff[0] = max(maxDiff[0], abs(root.val- minval), abs(maxval-root.val))
        print(root.val, minval, maxval, maxDiff[0])
        return (root.val, minval, maxval)

    traversal(root, float("inf"), float("-inf"))
    return maxDiff[0]

def constructFromPrePost(pre, post):

    rootval = post[-1]
    root = Node(rootval)
    if len(post) == 1:
        return root
          
    idxInPre = pre.index(rootval)
    idxInPost = post.index(root.val)
    toVal = post[idxInPost-1]
    toIdx = pre.index(toVal)
    subPre = pre[idxInPre+1 : toIdx]
    posttoIdx = post.index(pre[idxInPre+1]) 
    subPost = post[:posttoIdx+1]
    root.left = constructFromPrePost(subPre, subPost)
    
    subPre = pre[toIdx:]
    subPost = post[posttoIdx:idxInPost]
    root.right = constructFromPrePost(subPre, subPost)
    return root

def getAllElements(root1, root2):

    l = []
    def inorder(root, l):
        if not root:
            return 
        inorder(root.left, l)
        l.append(root.val)
        inorder(root.right, l)

    inorder(root1, l)
    inorder(root2, l)
    l.sort()
    return l

def kSmallestIndex(root, k):
    if not root:
        return False
    arr = [0]*2 
    def inorder(node):
        if not node:
            return 
        inorder(node.left)
        if arr[0] == k-1:
            arr[0] = k
            arr[1] = node.val
            return
        else:
            arr[0] += 1             
        inorder(node.right)
    inorder(root)
    print(arr)
    return arr[1]

def sumAtAllLevelNode(root):
    currmax = [float("-inf")]

    def postOrder(root):
        if not root:
            return 0
        left = postOrder(root.left)
        right = postOrder(root.right)
        currmax[0] = max( currmax[0], root.val + left + right )
        return root.val + max(left, right) 
    
    postOrder(root)
    return currmax[0]

# arr1 = [5,1,5,5,5,None, 5]
arr1 = [1,2,3]

arr2 = [5,3,6,2,4,None, None, 1]
root1 = None
root2 = None
n1 = len(arr1)
n2 = len(arr2)
root1 = createTree(root1, n1, 0, arr1)
root2 = createTree(root2, n2, 0, arr2)

print(sumAtAllLevelNode(root1))
# print(getMinAndMaxAtEachNode(root2))
pre = [1,2,4,5,3,6,7]
post = [4,5,2,6,7,3,1]
k = 3
# kSmallestIndex(root1, 1)
# LevelOrderTraversal2( constructFromPrePost(pre, post) )
# print(getAllElements(root1, root2))

# print(smallestFromLeaf2(root2))
# postOrder = [9,1,2,12,7,5,3,11,4,8]
# inOrder =   [9,5,1,7,2,12,8,4,3,11]
# root3 = constructTreeFromPostOrderAndInOrder (postOrder, inOrder)
# LevelOrderTraversal2(root3)
# printAllPathsFromRoot(root1)
# print(LevelOrderTraversal2(root1))
# LevelOrderTraversal2(mergeTwoTrees(root1, root2))

# print(AverageOfLevels(root1))
# print(duplicateSubTree(root1))
# print(widthOfBinaryTree(root1))
# print(boundaryoftree(root1))
# print(findTarget(root1, 2))
# print(findTargetSum(root1, 2))

# countSumOfLeftAndRightSubtrees(root2)
# printLeftAndRightSubtreesAtEachNode(root2)
# print(uniValue(root1))
# print(findTilt(root1))
# printTree(addOneRow(root1, v=1, d=3))
# tree2str(root1)
# printTree(str2tree("4(2(3)(1))(6(5))"))
# print(verticalOrderTraversal(root1))
# maxProduct(root1)

# printGrandParents(root)
# printTree(root)
# findBottomLeftValue(root)
# print(minimumAbsoluteDifference(root))
# print(findMode(root))
# print(checkEqualTree(root))
# print(diameter(root))
# print("Longest ", longestZigZag(root)
# levelorderTraversal(upsideDownBinaryTree(root))
# print(flipEquivalent(root1, root2))
# levelorderTraversal(searchBST(root1, 2))
# levelorderTraversal(searchBST(root1, -3))
# inOrderTraversal(insertIntoBST(root1, 2.5))
# print(deepestLeavesSum(root2))
# print(rangeSumBST(root2,6,10))
# print(distanceK(root2, 5, 2))
# print(countNodes(root1))
# print(sumEvenGrandparent(root))
# root = None
# n = len(arr)
# root = createTree(root, n, 0, arr)
# print("\nRecursive PreOrder Traversal:")
# preOrderTraversal(root)
# print("\nIterative PreOrder Traversal:")
# iterativePreorderTraversal(root)
# print("\nRecursive InOrder Traversal:")
# inOrderTraversal(root)
# print("\nIterative InOrder Traversal:")
# iterativeInOrderTraversal(root)
# print("\nRecursive PostOrder Traversal:")
# postOrderTraversal(root)
# print("\nIterative PostOrder Traversal:")
# iterativePostOrderTraversal(root)
# print("\nlevel Order Traversal")
# levelorderTraversal(root)
# print("\nZigZag level Order Traversal")
# print(zigzaglevelorderTraversal(root))
# print("\nLevel order bottom up")
# print(levelorderbottom(root))
# print("\nMinimum Depth")
# print(minDepth(root))
# print(f"\n Are {x} and {y} cousins ? ")
# print(isCousins(root, x, y))
# print("\n All Paths of Binary tree: ")
# print(binarytreepaths(root))
# print("\n All Paths of Binary tree where sum = : ")
# print(pathSum(root, 27))
# # print(smallestFromLeaf(root))
# print("\n Sum of all Paths = : ")
# print(sumNumbers(root))
# print("\nPath that has max sum:")
# print(maxPath(root))
# print("\n Total nodes in tree")
# print(countNodes(root))
# print("\n Flat tree structure:")
# print(flatten(root))
# print(" inverted tree is " )
# print(invertTree(root))
# print("Lowest Common Ancestor  BST : ")
# print(lowestCommonAncestorBST(root, 2,8))
# print(depthofallNodes(root))
# arr = [10,5,-3,3,2,None,11,3,-2,None,1]
# root = None
# n = len(arr)
# root = createTree(root, n, 0, arr)
# print(sumOfLeftLeaves(root))
# print(sumRootToLeaf(root))
# print(pathSum(root, 8))

# root = deleteNodeBST(root, k=3)
# levelorderTraversal(root)
# print(largestValue(root))
# root = convertBST(root)
# levelorderTraversal(root)
