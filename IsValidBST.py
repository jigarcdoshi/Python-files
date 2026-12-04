from collections import deque
from queue import Queue

import sys
MAX = sys.maxsize
MIN = -sys.maxsize-1
class Node(object):
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

def createTree(root, i, n, arr):
    if i < n:
        if arr[i] == None:
            return None
        root = Node(arr[i])
        root.left = createTree(root.left, 2*i+1, n, arr)
        root.right = createTree(root.right, 2*i+2, n, arr)
    return root

def inOrderTraversal(root):
    if root:
        inOrderTraversal(root.left)
        print(root.val, end=" ")
        inOrderTraversal(root.right)

def isValidBST(root):
    if not root:
        return True

    def dfsisValidBST(root, minv, maxv):
        if not root:
            return True 
        if root.val <= minv or root.val > maxv:
            return False
        return dfsisValidBST(root.left, MIN, root.val) and dfsisValidBST(root.right, root.val, MAX) 

    return dfsisValidBST(root, MIN, MAX)

def iterativeInorderTraversal(root):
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
           print(root.val)
           root = root.right      

def minDiffInBST(root):
    if not root:
        return
    prev = []
    diff = [sys.maxsize]
    q = []
    def inOrder(root):
        if not root:
            return 
        inOrder(root.left)
        q.append(root.val)
        if len(prev):
            diff.append(min(diff.pop(), root.val-prev.pop()))
        prev.append(root.val)
        inOrder(root.right)
            
    inOrder(root)
    print(q)
    return diff.pop()


arr = [71,62,84,14,None,None,88,None,None,None,None]
n = len(arr)
root = None
root = createTree(root, 0, n, arr)
inOrderTraversal(root)
print(isValidBST(root))
iterativeInorderTraversal(root)
print(minDiffInBST(root))



