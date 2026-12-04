from collections import deque
from queue import Queue
class Node(object):
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

def createTree(root, n, i, arr):
    if i < n:
        if arr[i]!=None:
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

def iterativePreOrderTraversal2(root):
    curr = root 
    stack = []
    while True:
        while curr: 
            print(curr.val)
            stack.append(curr)
            curr=curr.left
        if not len(stack):
            break
        curr = stack.pop()
        curr = curr.right
        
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

def iterativePostOrderTraversal2(root):
    if not root:
        return 
    curr = root
    stack1 = [root]
    stack2 = []
    while len(stack1): 
        root = stack1.pop()
        stack2.append(root)
        if root.left:
            stack1.append(root.left)
        if root.right:
            stack1.append(root.right)
    while len(stack2):
        root = stack2.pop()
        print(root.val, end = " ")

    print("\n")

def heightOftree(root):
    if not root: 
        return 0
    return 1+max(heightOftree(root.left), heightOftree(root.right))


def isBalancedBinaryTree(root):
    if not root:
        return True
    
    def postOrderTraversal(node):
        if not node: 
            return (True, 0)
        isBalancedL, leftSubtreeHeight  =  postOrderTraversal(node.left)
        isBalancedR, rightSubtreeHeight  =  postOrderTraversal(node.right)
        heightWithNode = 1+max(leftSubtreeHeight, rightSubtreeHeight)
        if isBalancedL and isBalancedR and abs(leftSubtreeHeight - rightSubtreeHeight) <= 1:
            return (True, heightWithNode)
        else:
            return (False, heightWithNode)
    isBalanced, height = postOrderTraversal(root)
    return (isBalanced, height)


def diameterofTree(root):

    maxDiameter =[0]
    def heightAtNode(node):
        if not node:
            return 0
        leftSubTree = heightAtNode(node.left)
        rightSubTree = heightAtNode(node.right)
        maxDiameter[0] = max(maxDiameter[0], 1+leftSubTree+rightSubTree)
        return 1+max(leftSubTree, rightSubTree)
    
    heightAtNode(root)
    return maxDiameter[0]

def maxPathSum(root):
    if not root:
        return 0 
    maxSum = [0]
    def helper(node):
        if not node:
            return 0
        leftSum = helper(node.left)
        rightSum = helper(node.right)
        nodeAndleftSum = max( 0, node.val+leftSum, leftSum)
        nodeAndrightSum = max( 0, rightSum, node.val+rightSum)
        maxSum[0] = max( maxSum[0], node.val+leftSum+rightSum)
        return max( node.val, nodeAndleftSum, nodeAndrightSum)
    
    helper(root)
    return maxSum[0]

arr = [10,8,12,7,9,11,13]
arr = [1,2,3, 4, 5, 6]
arr = [-10, 9, 20, 100, None, 15, 7]

root = None
n = len(arr)
root = createTree(root, n, 0, arr)
print("\nRecursive PreOrder Traversal:")
preOrderTraversal(root)
print("\nIterative PreOrder Traversal:")
iterativePreOrderTraversal2(root)
print("\nRecursive InOrder Traversal:")
inOrderTraversal(root)
print("\nIterative InOrder Traversal:")
iterativeInOrderTraversal(root)
print("\nRecursive PostOrder Traversal:")
postOrderTraversal(root)
print("\nIterative PostOrder Traversal:")
iterativePostOrderTraversal(root)
print("\n")
iterativePostOrderTraversal2(root)

print(heightOftree(root))


print(isBalancedBinaryTree(root))

print(diameterofTree(root))

print(maxPathSum(root))