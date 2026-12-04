class ListNode(object):
    def __init__(self,x):
        self.val = x
        self.next = None

class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def createTree(root, i, n, arr):
    if i < n:
        if arr[i]!=None:
            root = TreeNode(arr[i])
            root.left = createTree(root.left, 2*i+1, n, arr)
            root.right = createTree(root.right, 2*i+2, n, arr)
    return root

def createLinkedList(arr):
    root = None
    for i in arr:
        node = ListNode(i)
        if root == None:
            root = node
        else:
            curr = root
            while curr.next:
                curr=curr.next
            curr.next = node
    return root

def printLinkedList(root):
    if not root:
        return 
    curr = root
    while curr.next:
        print(curr.val,end="->")
        curr=curr.next
    print(curr.val)
    return         

def printTree(root):
    if not root:
        return 
    def dfs(node):
        if not node:
            return 
        print(node.val, end=" ")
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return 

def linkedListInTree(root1, root2):
    if not root2:
        return True
    if not root1:
        return False

    def dfs_helper(node, lnode):  
        if not lnode:
            return True
        if not node:
            return False
        if node.val != lnode.val:
            return False
        return dfs_helper(node.left, lnode.next) or dfs_helper(node.right, lnode.next)

    if dfs_helper(root1, root2):
        return True
    else:
        return linkedListInTree(root1.left, root2) or linkedListInTree(root1.right, root2)





arr1 = [  1,
        4,             4,
    None, 2,         2,   None,
None,None,1,None,   6,8,  None,None,
None,None, None,None,None,None,None,None,None,None, 1,3 ]

root1=None 
n = len(arr1)
i = 0
root1 = createTree(root1, i, n, arr1)
printTree(root1)
print("")
arr2 = [4,6,8]
root2 = createLinkedList(arr2)
printLinkedList(root2)

print(linkedListInTree(root1, root2))
