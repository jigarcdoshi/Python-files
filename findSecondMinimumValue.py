from collections import deque
class TreeNode(object):
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def findSecondMinimumValue(root):
    stack = []
    def preOrder(node):
        if node:
            if len(stack) < 2:
                if node.val not in stack:
                    stack.append(node.val)
                sorted(stack)
            else:
                if node.val < stack[0]:
                    stack[1], stack[0] = stack[0], node.val
                elif stack[0] < node.val < stack[1]:
                    stack[1] = node.val 
            preOrder(node.left)
            preOrder(node.right)
    
    preOrder(root)
    if len(stack) > 1:
        return stack[1]
    else:
        return -1


def leafSimilar(root1, root2):
    seq1 = []
    seq2 = []

    def postOrder(node, tree):
        if not node:
            return
        postOrder(node.left, tree)
        postOrder(node.right, tree)
        if node.left == None and node.right == None:
            if tree == 1:
                seq1.append(node.val)
            else:
                seq2.append(node.val)
    postOrder(root1, 1)
    postOrder(root2, 2)
    print(seq1, seq2)
    return seq1 == seq2
    
def goodNodes(root):
    res = []
    def dfs(node, path):
        if not node:
            return
        cond = True
        if len(path):
            for i in path:
                if i > node.val:
                    cond = False
        if cond:
            res.append(node.val)
        dfs(node.left, path+[node.val])
        dfs(node.right, path+[node.val])    

    dfs(root, [])
    return len(res) 

def levelOrderTraversal(root):
    if not root:
        return 
    d = deque()
    d.append(root)
    while len(d):
        node = d.popleft()
        print(node.val)
        if node.left:
            d.append(node.left)
        if node.right:
            d.append(node.right)
    return 

def delNodes(root, to_delete):
    res = []
    if not root:
        return res
    d = deque()
    if root.val in to_delete:
        d.append(root.left)
        d.append(root.right)
    else:
        d.append(root)

    while len(d):
        curr = d.popleft()




    
   

def createTree(root, i, n, arr):
    if i < n:
        if arr[i]:
            root = TreeNode(arr[i])
            root.left = createTree(root.left, 2*i+1, n, arr)
            root.right = createTree(root.right, 2*i+2, n, arr)
    return root 

def inOrderTraversal(root):
    if not root:
        return 
    inOrderTraversal(root.left)
    print(root.val)
    inOrderTraversal(root.right)


arr = [1,2,3,4,5,6,7]
root = None 
n = len(arr)
i = 0
root = createTree(root, i, n, arr)
# inOrderTraversal(root)
# print(findSecondMinimumValue(root))
# print(leafSimilar(root, root))
# print(goodNodes(root))
levelOrderTraversal(root)