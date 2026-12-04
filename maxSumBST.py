# Definition for a binary tree node.
from collections import deque
import sys
MAX = sys.maxsize
MIN = -sys.maxsize-1
class Node(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def createTree(root, i, n, arr):
    if i < n:
        if arr[i] == None:
            return None
        root = Node(arr[i])
        root.left = createTree(root.left, 2*i+1, n, arr)
        root.right = createTree(root.right, 2*i+2, n, arr)
    return root


class Solution(object):
    def maxSumBST(self, root):
        self.sum = 0
        def dfs(root):
            if not root:
                return [0, MAX, MIN, True]
            lsum, lmin, lmax, lisBST = dfs(root.left)
            rsum, rmin, rmax, risBST = dfs(root.right)
            thisSum = lsum + rsum + root.val 
            isBST = False
            if lmax < root.val and root.val < rmin and lisBST and risBST:
                isBST = True
                self.sum = max(self.sum, thisSum)
            return thisSum, min(lmin, root.val), max(rmax, root.val), isBST
        dfs(root)
        return self.sum

    def recoverBST(self, root):
        if not root:
            return 
        seq = [None, None, None]
        prev = [None]
        def inorder(root, seq, prev):
            if not root:
                return 
            inorder(root.left, seq, prev)
            if prev[0] and prev[0].val > root.val:
                if seq[0] is None:
                    seq[0] = prev[0]
                    seq[1] = root
                else:
                    seq[2] = root
            prev[0] = root 
            inorder(root.right, seq, prev)
            
        inorder(root, seq, prev)
        if seq[0] and seq[2]:
            seq[0].val , seq[2].val = seq[2].val, seq[0].val
        elif seq[0] and seq[1]:
            seq[0].val , seq[1].val = seq[1].val, seq[0].val

    def isSameTree(self, p, q):
        def preorder(p, q):
            if (not p and q) or (not q and p):
                return False
            if not p and not q:
                return True
            return p.val == q.val and preorder(p.left, q.left) and preorder(p.right, q.right)

        return preorder(p,q)

    def isSymmetric(self, root):
        s1 = deque()
        s2 = deque()
        if not root:
            return True
        else:
            s1.append(root)
            s2.append(root)
        same = True
        while s1 and s2 and same:
            p = s1.pop()
            q = s2.pop()
            if not p and not q:
                continue
            if (p and not q) or (q and not p):
                same = False
            if p and q:
                if p.val != q.val:
                  same = False
                else:
                    s1.append(p.left)
                    s1.append(p.right)
                    s2.append(q.right)
                    s2.append(q.left)
        return same




sol = Solution()
# arr = [1,3,None,None,2]
# # arr = [1,4,3,2,4,2,5,None,None,None,None,None,None,4,6]
# root = None
# n = len(arr)
# root = createTree(root, 0, n, arr)
# # print(sol.maxSumBST(root))
# print(sol.recoverBST(root))            


# arr1 = [1,2]
# arr2 = [1,None,2]
# p = None
# q = None
# p = createTree(p, 0, len(arr1), arr1)
# q = createTree(p, 0, len(arr2), arr2)
# print(sol.isSameTree(p,q))
arr3 = [1,2, 3]
root = None
root = createTree(root, 0, len(arr3), arr3)
print(sol.isSymmetric(root))