from queue import Queue
from collections import deque

class Node(object):
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

def createTree(root, n, i, arr):
    if i < n:
        root = Node(arr[i])
        root.left = createTree(root.left, n, 2*i+1, arr)
        root.right = createTree(root.right, n, 2*i+2, arr)
    return root

class Solution(object):
    def kthSmallest(self, root, k):
        q = []
        def helper(root):
            if not root:
                return
            helper(root.left)
            q.append(root.val)
            helper(root.right)

        helper(root)
        return q[k-1]
    
    def bstToGST(self, root):
        s = deque()
        sum = 0
        arr=[]
        def helper(root):
            if not root:
                return
            helper(root.left)
            s.append(root)
            helper(root.right)
        helper(root)
        print(s)
        while len(s):
            a = s.pop()
            if a.val != None:
                sum += a.val
                a.val = sum
        return root
        # print(arr)
        # n=len(arr)
        # root = None
        # root = createTree(root, n, 0, arr)

def treetoArray(root): 
    stack = [(root, False)]
    cur_sum = 0
    arr = []
    while stack:
        node, visited = stack.pop()
        if visited:
            arr.append(node.val)
        else:
            if node.left:
                stack.append((node.left, False))
            stack.append((node, True))
            if node.right:
                stack.append((node.right, False))
    return arr 

arr = [4,1,6,0,2,5,7,None,None,None,3,None,None,None,8]
root = None
n = len(arr)
root = createTree(root, n, 0, arr)
sol = Solution()
# print(sol.kthSmallest(root, 3))
root = sol.bstToGST(root)
print(treetoArray(root))

