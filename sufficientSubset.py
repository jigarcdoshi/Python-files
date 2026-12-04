# Definition for a binary tree node.
from collections import deque

class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def createBinaryTree(arr, i, n, root):
    if i < n:
        root = TreeNode(arr[i])
        root.left = createBinaryTree(arr, 2*i+1, n, root.left)
        root.right = createBinaryTree(arr, 2*i+2, n, root.right)
    return root

def printLevelOrderBinaryTree(root):
    if not root:
        return
    d = deque()
    d.append(root)
    output = []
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
        output.append(p)
    print(output)

class Solution(object):
    def sufficientSubset(self, root, limit):
        """
        :type root: TreeNode
        :type limit: int
        :rtype: TreeNode
        """
        if not root:
            return
        paths = []
        nodes = []
        def helper(node, path, nodepath):
            if not node.left and not node.right:
                if sum(path) < limit:
                    while sum(path) < limit:
                        path.pop()
                        temp = nodepath.pop()
                        del temp
                paths.append(path)
                return
            if node.left:
                helper(node.left, path+[node.left.val],nodepath+[node.left] )
            if node.right:
                helper(node.right, path+[node.right.val], nodepath+[node.right])     
        
        helper(root, [root.val], [root])
        print(paths)
        printLevelOrderBinaryTree(root)

arr = [1,2,3,4,-99,-99,7,8,9,-99,-99,12,13,-99,14]
root = None
n = len(arr)
root = createBinaryTree(arr, 0, n, root)
printLevelOrderBinaryTree(root)
sol = Solution()
sol.sufficientSubset(root, 1)