from collections import deque, defaultdict

class Node(object):
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
        self.random = None
        self.nextRight = None

class LinkedListNode(object):
    def __init__(self, val, prev=None, next=None):
        self.data = val
        self.prev = prev
        self.next = next

class Iterator(object):
    def __init__(self, root):
        self.pointer = root
        self.stack = [root]
        self.insertleftSubtree(root)
 
    def insertleftSubtree(self, curr):
        while curr.left:
            self.stack.append(curr.left)
            curr = curr.left
        
    def next(self):
        if len(self.stack):
            curr = self.stack.pop()
            if curr.right:
                self.stack.append(curr.right)
                self.insertleftSubtree(curr.right)
            return curr
        else:
            return None



# your task is to complete this function
# function should print the left view of the binary tree
# Note: You aren't required to print a new line after every test case

def createBinaryTree(i, arr, node, n,):
    if i < n and arr[i] != None:
        node = Node(arr[i])
        node.left =  createBinaryTree( 2*i+1, arr, node.left, n )
        node.right = createBinaryTree( 2*i+2, arr, node.right, n)
    return node

class Solution:
    def isSubTree(self, T, S):
        # Code here
        def checkTree(p, q):
            if not p and not q:
                return True
            if (not p) or (not q) or p.data != q.data:
                return False 
            return checkTree(p.left, q.left) and checkTree(p.right, q.right)

        def dfs(node, searchNode):
            if not node:
                return False
            if node.data == searchNode.data:
                if checkTree(node, searchNode):
                    return True
            if (dfs(node.left, searchNode) or dfs(node.right, searchNode)):
                return True
            else:
                return False

        return dfs(T,S)

    def isSubTreeEfficient(self, T, S):
        inOrderT = []
        inOrderS = []
        preOrderT = []
        preOrderS = [] 

        def inOrderTraversal(node, result):
            if node.left:
                inOrderTraversal(node.left, result)
            else:
                result+=['$']
            
            result+=[str(node.data)]
            if node.right:
                inOrderTraversal(node.right, result)
            else:
                result+=['$']
            


        def preOrderTraversal(node, result):
            if not node:
                result.append("$")
                return
            result.append(str(node.data))
            preOrderTraversal(node.left, result)
            preOrderTraversal(node.right, result)
        
        inOrderTraversal(T, inOrderT)
        inOrderTraversal(S, inOrderS)
        preOrderTraversal(T, preOrderT)
        preOrderTraversal(S, preOrderS)

        inOrderT = "".join(inOrderT)
        inOrderS = "".join(inOrderS)
        preOrderT = "".join(preOrderT)
        preOrderS = "".join(preOrderS)

        print(inOrderT)
        print(inOrderS)
        print(preOrderT)
        print(preOrderS)

        return inOrderS in inOrderT and preOrderS in preOrderT

    def isUniValue(self,node, data):
        if not node:
            return True
        if node.data != data:
            return False
        return self.isUniValue(node.left, data) and self.isUniValue(node.right, data)
        
    def singlevaluedhelper(self, root, count):
        if not root:
            return
        if self.isUniValue(root, root.data):
            count[0]+=1
        self.singlevaluedhelper(root.left, count)
        self.singlevaluedhelper(root.right, count)

    def singleValued(self, root):
        count = [0] 
        self.singlevaluedhelper(root, count)
        return count

    def countSingleRec(self, node, count):
        if not node:
            return True
        l = self.countSingleRec(node.left, count)
        r = self.countSingleRec(node.right, count)
        if node.left and node.data != node.left.data:
            return False 
        if node.right and node.data != node.right.data:
            return False
        count[0]+=1
        return True

    
    def countSingle(self, root):
        count=[0]
        self.countSingleRec(root,count)
        return count[0]

    def numTrees(self, N):
        dp = [1]*(N+1)
        for nodes in range(2, N+1):
            total = 0
            for root in range(1, nodes+1):
                left = root-1 
                right = nodes-root
                total += dp[left]*dp[right]
            dp[nodes] = total
        
        return dp[N]

    def iterativeInOrderTraversal(self, root):
        if not root:
            return []
        stack = [root]
        result  = []
        curr = root
        while len(stack):
            while curr.left:
                stack.append(curr.left)
                curr=curr.left
            curr = stack.pop()
            result.append(curr.data)
            if curr.right:
                stack.append(curr.right)
                curr=curr.right
        return result
    
    def preOrderTraversalIterative(self, root):
        result = []
        stack = [root]
        while len(stack):
            node = stack.pop()
            result.append(node.data)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return result

    def postOrderTraversalIterative(self, root):
        result = []
        stack = [root]
        stack2 = []
        while len(stack):
            node = stack.pop()
            stack2.append(node)
            if (node.left):
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        while len(stack2):
            node = stack2.pop()
            result.append(node.data)
        return result

    def verticalTravsersalTree(self, root):

        d = defaultdict(list)

        def dfs(node, val):
            if not node:
                return
            d[val].append(node.data)
            dfs(node.left, val-1)
            dfs(node.right, val+1)

        dfs(root, 0)
        result = []
        for key in sorted(d.keys()):
            result+=d[key]
        return result

    def boundaryTraversal(self, root): 
        d = deque()
        d.append(root)
        goingdown = []
        goingup = []
        result = []
        while d:
            l = len(d)
            p = []
            for _ in range(l):
                node = d.popleft()
                p.append(node.data)
                if node.left:
                    d.append(node.left)
                if node.right:
                    d.append(node.right)
            if len(p)>1:
                goingdown.append(p[0])
                goingup.append(p[-1])
            else:
                goingdown.append(p[0])
        for i in goingdown:
            result.append(i)
        for i in reversed(goingup):
            result.append(i)
        return result

    def boundaryTraversal2(self, root):
        if not root:
            return []
        result = []
        
        def printLeaf(node):
            if not node:
                return 
            if node.left == None and node.right == None:
                result.append(node.data)
            printLeaf(node.left)
            printLeaf(node.right)
        
        def printLeftBoundary(node):
            if not node:
                return 
            if node.left:
                result.append(node.data)
                printLeftBoundary(node.left)
            elif node.right:
                result.append(node.data)
                printLeftBoundary(node.right)

        right = []
        def printRightBoundary(node):
            if not node:
                return 
            if node.right:
                right.append(node.data)
                printRightBoundary(node.right)
            elif node.left:
                right.append(node.data)
                printRightBoundary(node.left)
        
        result.append(root.data)
        printLeftBoundary(root.left)
        printLeaf(root.left)
        printLeaf(root.right)
        printRightBoundary(root.right)
        result+=list(reversed(right))
        return result

    def createTree(self, parent, N):
        d = defaultdict(list)
        for i,v in enumerate(parent):
            d[v].append(i)
        q = deque()
        
        root = Node(d[-1][0])
        q.append(root)
        while len(q):
            node = q.popleft()
            print(node.data)
            if node.data in d:
                l,r = None, None
                if len(d[node.data]) == 1:
                    l = d[node.data][0]
                else:
                    l,r = d[node.data][0], d[node.data][1]
                if l:
                    node.left = Node(l)
                    q.append(node.left)
                if r:
                    node.right = Node(r)
                    q.append(node.right)
        return root


    def buildTreeHelper(self, inorder, preorder, n):
        node = None
        if n:
            val = preorder[0]
            node = Node(val)
            index = inorder.index(val)
            leftsubtreeinorder = inorder[0:index]
            rightsubtreeinorder = inorder[index+1:]
            leftsubtreepreorder = []
            rightsubtreepreorder = []
            for i in preorder:
                if i in leftsubtreeinorder:
                    leftsubtreepreorder.append(i)
                if i in rightsubtreeinorder:
                    rightsubtreepreorder.append(i)
            
            node.left = self.buildTreeHelper(leftsubtreeinorder, leftsubtreepreorder, len(leftsubtreeinorder))
            node.right = self.buildTreeHelper(rightsubtreeinorder, rightsubtreepreorder, len(rightsubtreeinorder))
            
        return node
    
    def printTree(self, root):
        if not root:
            return
        result = [] 
        def postOrderTraversal(node):
            if not node:
                return
            postOrderTraversal(node.left)
            postOrderTraversal(node.right)
            result.append(node.data)

        postOrderTraversal(root)
        return result
    
    def buildtree(self, inorder, preorder, n):
        root = self.buildTreeHelper(inorder, preorder, n)
        return self.printTree(root)

    def splitarr(self, arr):
        index = 0
        node = arr[0]
        possible = True
        i = 0
        while i < len(arr) and arr[i]<=node:
            i=i+1 
        left = arr[1:i]
        right = arr[i:]
        for val in right:
            if val < node:
                possible = False
        index = i
        return possible, index
    
    def canRepresentBST(self, arr):
        if not len(arr) or len(arr) == 1:
            return True
        cansplit, index = self.splitarr(arr)
        if not cansplit:
            return False
        print(arr[1:index])
        print(arr[index:])
        return self.canRepresentBST(arr[1:index]) and self.canRepresentBST(arr[index:])
            
    def LCABinaryTree(self, root, p, q):
        if not root:
            return None 
        if root.data == p or root.data == q:
            return root.data
        lp = self.LCABinaryTree(root.left, p, q)
        rp = self.LCABinaryTree(root.right, p, q)
    
        if lp == None and rp == None:
            return None 
        elif lp != None and rp != None:
            return root.data
        else:
            return rp if lp == None else lp

    def printDifferentPathsofTree(self, root):
        paths = []
        maxsum = [0]
        def helper(node, curr_path):
            if not node:
                return
            if node.left == None and node.right == None:
                maxsum[0] = max(maxsum[0], sum(curr_path))
                paths.append(curr_path)
                return
            else:
                if node.left:
                    helper(node.left, curr_path+[node.left.data])
                if node.right:
                    helper(node.right, curr_path+[node.right.data])
            
        helper(root, [root.data])
        print(paths)
        return maxsum[0]

    def oddEvenLevelDifference(self, root):
        q = deque()
        q.append(root)
        level=1 
        sumOddLevel = 0 
        sumEvenLevel = 0
        while len(q):
            l = len(q)
            p = []
            for i in range(l):
                node = q.popleft()
                p.append(node.data)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if level%2:
                sumOddLevel+=sum(p)
            else:
                sumEvenLevel+=sum(p)
            level=level+1
        return sumOddLevel-sumEvenLevel

    def findAncestors(self, root, target):
        if not root:
            return None
        if root.data == target:
            return None
        
        def helper(node, curr_path, target):
            if not node:
                return 
            if node.data == target:
                curr_path.pop()
                for i in curr_path:
                    print(i, end=" ")
                return
            else:
                if node.left:
                    helper(node.left, curr_path+[node.left.data], target)
                if node.right:
                    helper(node.right, curr_path+[node.right.data], target)
        
        helper(root, [root.data], target)


    def removeOutsideRange(self, root, Min, Max):
        if not root:
            return None 
        root.left = self.removeOutsideRange(root.left, Min, Max)
        root.right = self.removeOutsideRange(root.right, Min, Max)
        if root.data < Min:
            rChild = root.right
            return rChild
        if root.data > Max:
            lChild = root.left
            return lChild
        return root

   

    # def findNode(self, root, target):
    #     if not root:
    #         return None
    #     if root.data == target:
    #         return True
    #     if root.data < target:
    #         return self.findNode(root.right, target)
    #     return self.findNode(root.left, target)

    # def isPairPresent(self, root, target):
    #     if not root:
    #         return False
    #     self.map[root.data] = True 
    #     otherNode = target - root.data
    #     if otherNode == root.data:
    #         return False 
    #     else:
    #         if otherNode in self.map:
    #             return True
    #         elif self.findNode(root, otherNode):
    #             return True
        
    #     return (self.isPairPresent(root.left, target) or self.isPairPresent(root.right, target))
    
        
    def isPairPresent2(self, root, target ):
        if not root:
            return False
        map = defaultdict(bool)

        def inorder(node, target):
            if not node:
                return False
            if inorder(node.left, target):
                return True
            if target-node.data in map:
                return True
            else:
                map[node.data] = True
            if  inorder(node.right, target):
                return True
            return False
        
        return inorder(root, target)

    def isSumTree(self, root):
        if not root:
            return True

        def postOrderTraversal(node):
            if not node:
                return (0, True)
            if node.left == None and node.right == None:
                return (node.data, True)
            lvalue, isleftSumTree = postOrderTraversal(node.left)
            rvalue, isRightSumTree = postOrderTraversal(node.right)
            if isleftSumTree and isRightSumTree and node.data == (lvalue+rvalue):
                print("This tree is ok!")
                return (node.data+lvalue+rvalue, True)
            else:
                return (-1, False)

        _, result = postOrderTraversal(root)
        return result

    def transformTree(self, root):
        if not root:
            return None 
        def inOrderReverse(node, summ):
            if not node:
                return None
            inOrderReverse(node.right, summ)
            temp = node.data 
            node.data = sum(summ)
            summ.append(temp) 
            inOrderReverse(node.left, summ)

        inOrderReverse(root, [])
        return root

    def LevelOrderTraversal(self, root):
        q = deque()
        q.append(root)
        while len(q):
            l = len(q)
            p = []
            for _ in range(l):
                node = q.popleft()
                p.append(node.data)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            print(p, end= " ")


    def cloneBinaryTreeRandomPointer(self, root):
        if not root:
            return None 
        d = deque()
        d.append(root)
        map = defaultdict(Node)
        map[root] = Node(root.data)
        while len(d):
            l = len(d)
            for _ in range(l):
                node = d.popleft()
                cloneNode = map[node]
                if node.random:
                    if node.random not in map:
                        tempNode = Node(node.random.data)
                        map[node.random] = tempNode
                    cloneNode.random = map[node.random]
                if node.left:
                    d.append(node.left)
                    if node.left not in map:
                        tempNode = Node(node.left.data)
                        map[node.left] = tempNode
                    cloneNode.left = map[node.left]
                if node.right:
                    d.append(node.right)
                    if node.right not in map:
                        tempNode = Node(node.right.data)
                        map[node.right] = tempNode
                    cloneNode.right = map[node.right]
        return map[root]

    map = defaultdict(Node)

    def getMaxHelper(self, root):
        if not root:
            return 0
        if root.left == None and root.right == None:
            return (root.data)
        if root in self.map:
            return self.map[root]
        ld = self.getMaxHelper(root.left)
        rd = self.getMaxHelper(root.right)
        maxval = max( root.data, (ld+rd) )
        self.map[root] = maxval 
        return maxval

    def MaximumSumNonAdjacentNodes(self, root):
        if not root:
            return 0
        if root.left == None and root.right == None:
            return root.data
        
        max_val_of_left = 0 
        max_val_of_right = 0
        max_val_of_left = self.getMaxHelper(root.left)
        max_val_of_right = self.getMaxHelper(root.right)
        
        max_val_of_leftleft = 0 
        max_val_of_leftright = 0 
        max_val_of_rightleft = 0 
        max_val_of_rightright = 0 
        if root.left and root.left.left:
            max_val_of_leftleft = self.getMaxHelper(root.left.left)
        if root.left and root.left.right:
            max_val_of_leftright = self.getMaxHelper(root.left.right)
        if root.right and root.right.left:
            max_val_of_rightleft = self.getMaxHelper(root.right.left)
        if root.right and root.right.right:
            max_val_of_rightright = self.getMaxHelper(root.right.right)

        # case 1 take root and grandchildren 
        case1 = root.data + max_val_of_leftleft + max_val_of_leftright + max_val_of_rightleft + max_val_of_rightright 
        # case 2 Dont take root but take childrens
        case2 = max_val_of_left + max_val_of_right

        return max( case1, case2 )


    def ExtremeNodes(self, root):
        result = []
        if not root:
            return result
        d = deque()
        d.append(root)
        level = 1

        while len(d):
            l = len(d)
            p = []
            for _ in range(l):
                node = d.popleft()
                p.append(node.data)
                if node.left:
                    d.append(node.left)
                if node.right:
                    d.append(node.right)
            if level%2:
                result.append(p[-1])    
            else:
                result.append(p[0])
            level+=1
        return result

    def LargestBST(self, root):
        if not root:
            return None 

        def postOrderTraversal(node):
            if not node: 
                return [True, 0, float("inf"), float("inf") ]
            lBST, lcount, lmin, lmax = postOrderTraversal(node.left)
            rBST, rcount, rmin, rmax = postOrderTraversal(node.right)

            if not node.left and not node.right: 
                return [True, 1, node.val, node.val]
            if not lBST or not rBST or lmax > node.data or rmin < node.data:
                return [False, max(lcount, rcount), float("-inf"), float("inf")]
            cBST = True
            cCount = 1+lcount+rcount
            cmin = lmin if node.left else node.data
            cmax = rmax if node.right else node.data  
            return [cBST, cCount, cmin, cmax]

        return postOrderTraversal(root)

    def connectNodes(self, root):
        d = deque()
        d.append(root)
        while len(d):
            l = len(d)
            prev = None
            for _ in range(l):
                node = d.popleft()
                if prev:
                    prev.nextRight = node
                if node.left:
                    d.append(node.left)
                if node.right:
                    d.append(node.right)
                prev = node
        return root
    
    def KDistanceNodes(self, root, target, K):
        # By Level order traversal 
        # Create adjacency list 
        d = deque()
        d.append(root)
        adjList = defaultdict(list)

        while len(d):
            l = len(d)
            for _ in range(l):
                node = d.popleft()
                if node.left:
                    adjList[node.data].append(node.left.data)
                    adjList[node.left.data].append(node.data)
                    d.append(node.left)
                if node.right:
                    adjList[node.data].append(node.right.data)
                    adjList[node.right.data].append(node.data)
                    d.append(node.right)
            
        print(adjList)

        def bfs(node):
            d = deque()
            d.append(node)
        
        visited = set()
        visited.add(target)
        d = deque()
        d.append(target)
        currentlevel = 0 

        while len(d):
            l = len(d)
            for _ in range(l):
                node = d.popleft()
                for i in adjList[node]:
                    if i not in visited:
                        d.append(i)
            currentlevel += 1
            if currentlevel == K:
                print(d)
                break 
        return d

    head = None
    prev = None
    def bToDLL(self, root):
        if not root:
            return None
        
        def inOrder(node):
            if not node:
                return None 
            inOrder(node.left)
            if node.left == None and self.head == None:
                self.head = LinkedListNode(node.data)
                self.prev = self.head
            else:
                tempNode = LinkedListNode(node.data)
                self.prev.next = tempNode
                tempNode.prev  = self.prev
                self.prev = tempNode
            inOrder(node.right)
            
            
        inOrder(root)
        return self.head

    count = 0
    def KSumPaths(self, root, K):
        
        def KsumPathHelper(node, k):
            if not node:
                return []
            if node.left == None and node.right == None:
                return [node.data]
            left = KsumPathHelper(node.left, k)
            right = KsumPathHelper(node.right, k)
            currSumleft = [node.data + i for i in left]
            currSumright = [node.data + i for i in right]
            print(f'Adding {node.data} to {left}')
            print(f'Adding {node.data} to {right}')
            if node.data == k:
                self.count+=1 
            for j in currSumleft:
                if j == k:
                    self.count+=1 
            for j in currSumright:
                if j == k:
                    self.count+=1 
            return currSumright+currSumleft+[node.data]

        KsumPathHelper(root, K)
        return self.count

        
    def mergeBST(self, root1, root2):
        iter1 = Iterator(root1)
        iter2 = Iterator(root2)
        mergeList = []
        curr1 = iter1.next()
        curr2 = iter2.next()
            
        while True:
            if curr1 == None and curr2 == None:
                break
            if curr1 and curr2:
                if curr1.data < curr2.data:
                    mergeList.append(curr1.data)
                    curr1 = iter1.next()
                else:
                    mergeList.append(curr2.data)
                    curr2 = iter2.next()                    
            if curr1 == None:
                while curr2 != None:
                    mergeList.append(curr2.data)
                    curr2 = iter2.next()
                break
            if curr2 == None:
                while curr1 != None:
                    mergeList.append(curr1.data)
                    curr1 = iter1.next()
                break
        return mergeList

    def numberOfTurns(self, root, firstNode, secondNode):
        adjList = defaultdict(Node)
        d = deque()
        d.append(root)
        while len(d):
            l = len(d)
            for _ in range(l):
                node = d.popleft()
                if node.left:
                    adjList[node.data].append(node.left.data)
                    adjList[node.left.data].append(node.data)
                    d.append(node.left)
                if node.right:
                    adjList[node.data].append(node.right.data)
                    adjList[node.right.data].append(node.data)
                    d.append(node.right)
        print(adjList)
        #BFS from start node and once we reach SecondNode then minimum distance 
        # is basically the number of turns

        q = deque()
        q.append(firstNode)
        visited = set()
        visited.add(firstNode)
        dist = 0 
        found = False
        while len(q) and not found:
            l = len(q)
            for _ in range(l):
                node = q.popleft()
                if node == secondNode:
                    found = True
                    break
                for child in d[node]:
                    if child not in visited:
                        visited.add(child)
                        q.append(child)
            dist+=1 
        return dist

    def numberOFTurns(self, root):
        if not root:
            return 
        def LCAHelper(node, p, q):
            if not node:
                return None 
            if node.data == p or node.data == q:
                return node
            left = LCAHelper(node.left, p, q)
            right = LCAHelper(node.right, p, q)
            if left == None and right == None:
                return None
            return node
            
# [["E","E","E","E","E"],
#  ["E","E","M","E","E"],
#  ["E","E","E","E","E"],
#  ["E","E","E","E","E"]]

#  ["B","1","1","1","B"],
#  ["B","1","M","1","B"],
#  ["B","1","1","1","B"],
#  ["B","B","B","B","B"]

    def mineSweep(self, board, click):
        rows = len(board)
        cols = len(board[0])

        dirx = [-1, -1, -1, 0,  0, 1, 1, 1]
        diry = [-1,  0,  1, -1, 1, -1, 0, 1]

        x, y = click

        def getAdjacentMines(r, c, board):
            countMines = 0 
            for i in range(8):
                rr = r+dirx[i]
                cc = c+diry[i]
                if rr < 0 or cc < 0 or rr >=rows or cc >=cols:
                    continue
                if board[rr][cc] == "M":
                    countMines +=1 
            return countMines 

        def dfs(x,y, board):
            if x < 0  or y < 0 or x >= rows  or y >= cols:
                 return
            if board[x][y] == "B" or board[x][y].isdigit():
                return
            numMines = getAdjacentMines(x, y, board)
            if numMines:
                board[x][y] = str(numMines)
            else:
                board[x][y] = "B"
                for i in range(8):
                    xx = x+dirx[i]
                    yy = y+diry[i]
                    dfs(xx, yy, board)

        if board[x][y] == "M":
            board[x][y] = "X"
        else:
            dfs(x,y, board)
        return (board)

sol = Solution()

board = [["E","E","E","E","E"],
         ["E","E","M","E","E"],
         ["E","E","E","E","E"],
         ["E","E","E","E","E"]]
click = [3,0]

sol.mineSweep(board, click)

def printLinkedList(head):
    if head == None:
        return 
    curr = head
    while curr: 
        print(curr.data, end = "->")
        curr = curr.next



def verticalOrderTraversal(root):
    if not root:
        return 
    d = defaultdict(list)

    def inorder(node, val):

        if not node:
            return 
        d[val].append(node.val)
        inorder(node.left, val-1)
        inorder(node.right, val+1)

    inorder(root, 0)
    print(d)





arr = [70, 20, 30, 10, 10]
arr = [2,1,6,None, None, 3,7]
arr = [10,2,3,5,11,6,4,None,14, None, None, 8, 12, None, 9, None, None, 7,1 ]
arr = [6,6,3,None, 2, 9, 3, None, None, None, 8, 8, 2]
arr = [15, 10, 20, 8, 12, 16, 25]
arr = [1, 3,-1, 2,1,4,5, None, None, 1, None, 1, 2, None, 6]
arr = [7,3,10,2,6,9, None, 1, None, 5, None, 8, None, None, None, None, None, None, None, 4]
arr = [1,2,3,4,5,6,7,8, None, None, None, 9, 10]
arr = [15, 10, 20, 8, 12, 16, 25]

i = 0 
root = createBinaryTree(i, arr, None , len(arr))
sol.LevelOrderTraversal( root )
# sol.numberOfTurns(root, 5 )
verticalOrderTraversal(root)


it = Iterator(root)
while True:
    curr = it.next()
    if not curr:
        break
    else:
        print(curr.data)

print(sol.KSumPaths(root, 5))

head = sol.bToDLL(root)

printLinkedList(head)

sol.KDistanceNodes(root, 8, 2)

sol.connectNodes(root)

print(sol.largestBST(root))

print(sol.ExtremeNodes(root))

sol.MaximumSumNonAdjacentNodes(root)

tree = Node(1);
tree.left = Node(2);
tree.right = Node(3);
tree.left.left = Node(4);
tree.left.right = Node(5);
tree.random = tree.left.right;
tree.left.left.random = tree;
tree.left.right.random = tree.right;
sol.LevelOrderTraversal( tree )

root = sol.cloneBinaryTreeRandomPointer(tree)


# arr = [10, -2, 7, 8, -4]
# arr  = [1,2,3,4,5,6,8,7]
# arr = [2,4,3]
i = 0 
root = createBinaryTree(i, arr, None , len(arr))
sol.LevelOrderTraversal( sol.transformTree(root) )

print(sol.isSumTree(root))

print(sol.isPairPresent2(root, 8))


sol.findAncestors(root, 7)
sol.oddEvenLevelDifference(root)

print(sol.printDifferentPathsofTree(root))


print(sol.canRepresentBST(arr))

# print(sol.numTrees(384))

N = 4
# inorder = [3, 1, 4, 0, 5, 2]
# preorder = [0, 1, 3, 4, 2, 5]

inorder = [1,6,8,7]
preorder = [1,6,7,8]

print(sol.buildtree(inorder, preorder, N))



arr = [-1,0,0,1,1,3,5]
N = 7
root = sol.createTree(arr, N)


arr = [1, 2, 3, 4, 5, 6, 7, None, None, 8, 9]
i = 0 
root = createBinaryTree(i, arr, None , len(arr))

print(sol.boundaryTraversal(root))
print(sol.boundaryTraversal2(root))

print(sol.verticalTravsersalTree(root))

print(sol.postOrderTraversalIterative(root))

print(sol.preOrderTraversalIterative(root))

print(sol.iterativeInOrderTraversal(root))
print(sol.singleValued(root))
print(sol.countSingle(root))

arr = [26, 10, 3, 4, 6, None, 3, None, None, None, 25]
i = 0 

T = createBinaryTree(i, arr, None , len(arr))
arr = [10, 4, 6, None, 30]
i = 0 
S = createBinaryTree(i, arr, None , len(arr))
print(sol.isSubTree(T,S))
print(sol.isSubTreeEfficient(T,S))
