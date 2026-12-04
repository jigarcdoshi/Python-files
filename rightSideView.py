from queue import Queue
from collections import deque

class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution(object):
    def rightSideView(self, root):
        q = deque()
        if not root:
            return output 
        q.append(root)
        output = []
        while len(q):
            l = len(q)
            path = []
            for _ in range(l):
                temp = q.popleft()
                path.append(temp.val)
                if temp.left:
                    q.append(temp.left)
                if temp.right:
                    q.append(temp.right)
            if path:
                output.append(path[-1])
        return output



def addOrderLevel( root, i, n, arr):
    if i < n:
        root = TreeNode(arr[i])
        root.left = addOrderLevel(root.left, 2*i+1, n, arr)
        root.right = addOrderLevel(root.right, 2*i+2, n, arr)
    return root

def inOrder(root):
    if root != None:
        inOrder(root.left)
        print(root.val, end = " ")
        inOrder(root.right) 

arr = [1,2,3,None,5,None,4]
n = len(arr)
root = None 
root = addOrderLevel(root, 0, n, arr)
inOrder(root)
sol = Solution()
print(sol.rightSideView(root))


