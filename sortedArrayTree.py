class TreeNode(object):
    def __init__(self, x):
        self.x = x
        self.left = None
        self.right = None

class Solution(object):
    def sortedArray(self, nums):
        if not len(nums):
            return None
        
        l,r = 0,len(nums)-1
        if l <= r:
            mid = (l+r)//2
            root = TreeNode(nums[mid])
            root.left = self.sortedArray(nums[:mid])
            root.right = self.sortedArray(nums[mid+1:])
            return root
        
    def sortedListtoBST(self, head):
        if not root:
            return None
        if not root.next:
            return TreeNode(head.val)
        slow, fast = head, head.next.next 
        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next
        temp = slow.next
        slow.next = None
        root = TreeNode(temp.val)
        root.left = sortedListtoBST(head)
        root.right = sortedListtoBST(temp.next)
        return root
        
        
sol = Solution()
root = sol.sortedArray([-10,-3,0,5,9])
print(root)