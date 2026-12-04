# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


def createTree(root, i, n, arr):
    if i < n:
        if arr[i]:
            root = TreeNode(arr[i])
            root.left  = createTree(root.left, 2*i+1, n, arr)
            root.right = createTree(root.right, 2*i+2, n, arr)
            return root

class Solution(object):
    def isBalanced(self, root):
        if not root:
            return False
        def helper(root):
            if not root:
                return 0
            lh = helper(root.left)
            rh = helper(root.right)

            if lh == -1 or rh == -1:
                return -1 
            if abs(lh-rh) > 1:
                return -1 
            return max(lh, rh)+1

        if helper(root) > -1:
            return True
        else:
            return False

    def maximumDepth(self, root):
        if not root:
            return 0
        
        def helper(root):
            if not root:
                return 0
            lh = helper(root.left)
            rh = helper(root.right)
            return max(lh,rh)+1

        return helper(root)
    


arr = [3,9,20,None,None,15,7]
root = None 
n = len(arr)
root = createTree(root, 0, n, arr)
print(root)
sol = Solution()
print(sol.isBalanced(root))
print("\nMaximum Depth")
print(sol.maximumDepth(root))
