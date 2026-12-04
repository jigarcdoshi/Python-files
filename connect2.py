from collections import deque
from queue import Queue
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
        root.left  =  createTree(root.left, 2*i+1, n, arr)
        root.right =  createTree(root.right, 2*i+2, n, arr)
    return root

def inOrderTraversal(root):
    if root:
        print(root.val, end=" ")
        inOrderTraversal(root.left)
        inOrderTraversal(root.right)

def levelOrderTraversal(root):
    q = deque()
    if not root:
        return
    q.append(root)
    output = []
    while len(q):
        l = len(q)
        p = deque()
        for i in range(l):
            temp = q.popleft()
            p.append(temp)
            output.append(temp.val)
            if temp.left:
                q.append(temp.left)
            if temp.right:
                q.append(temp.right)

        node = head = p.popleft()
        arr = [head.val]
        while len(p):
            temp = p.popleft()
            arr.append(temp.val)
            node.next = temp
            node = temp
        output.append("#")
    return root

def nextNodeTraversal(root):
    if not root:
        return
    node = root
    while node:
        print(node.val)
        node = node.next
    nextNodeTraversal(root.left)

arr =  [1,2,3,4,5,None,7]
root = None
root = createTree(root, 0, len(arr), arr)
inOrderTraversal(root)
root = levelOrderTraversal(root)
nextNodeTraversal(root)