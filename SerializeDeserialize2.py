# this is to serialize and deserialize regular Binary tree

#The idea is to use Pre Order Traversal to generate an array 

# Definition for a binary tree node.

from collections import deque
from collections import defaultdict

class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def createTree(root, n, i, arr):
    if i < n:
        if arr[i] != None:
            root = TreeNode(arr[i])
            root.left = createTree(root.left, n, 2*i+1, arr)
            root.right = createTree(root.right, n, 2*i+2, arr)
    return root


class Codec:

    def serialize(self, root):
        
        def helper_serialize(node, s):
            if not node:
                s+="None,"
            else:
                s += str(node.val) + ","
                s = helper_serialize(node.left, s)
                s = helper_serialize(node.right, s)
            return s

        arr = helper_serialize(root, "")
        print(arr)
        return arr
   
    def deserialize(self, data):
        arr = data.split(",")

        def deserialize_helper(arr):
            if arr[0] == "None":
                arr.pop(0)
                return
            else:
                root = TreeNode(int(arr[0]))
                arr.pop(0)
                root.left = deserialize_helper(arr)
                root.right = deserialize_helper(arr)
            return root
        
        root = deserialize_helper(arr)
        return root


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



arr = [1,2,3,4, 5, 6, 7]
root = createTree(None, len(arr), 0, arr)
# Your Codec object will be instantiated and called as such:
codec = Codec()
data = codec.serialize(root)
root = codec.deserialize(data)
print(LevelOrderTraversal2(root))