# Definition for a binary tree node.
from collections import defaultdict
class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Node(object):
    def __init__(self,x):
        self.val = x
        self.next = None

class Solution(object):

    def findFrequentTreeSum(self, root):
        if not root:
           return []
        d = defaultdict(int)
        
        def postOrderTraversalTree(root):
            if not root:
                return 0
            summ = root.val + postOrderTraversalTree(root.left) + postOrderTraversalTree(root.right)
            print(f"{root.val} -> {summ}")
            d[summ]+=1
            
            return summ
        postOrderTraversalTree(root)
        res=[]
        maxv = max(d.values())
        for i in d:
            if d[i] == maxv:
                res.append(i)
        return res

    def isSubtree(self, s, t):
        
        def isSame(s1, t1):
            if (not s1 and not t1):
                return False
            if not s1 or not t1:
                return False
            if s1.val != t1.val:
                return False
            return isSame(s1.left, t1.left) and isSame(s1.right, t1.right)
        if not s:
            return False
        if isSame(s,t):
            return True
        return self.isSubtree(s.left, t) or self.isSubtree(s.right, t)
             
    def rotate(self, nums, k):
        def Reverse(nums, l, r):
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1
        nums.reverse()
        Reverse(nums, 0, k-1)
        Reverse(nums, k, len(nums)-1 )
        return nums

    def rotateRight(self, head, k):
        if not head:
            return None
        end = head
        count=1 
        while end.next:
            end=end.next
            count+=1
        # print(count)
        k%=(count) 
        # print(k)
        if k == 0:
            return head 
        j=count-k-1
        curr=head 
        while j:
            # print(curr.val, end="->\n")
            curr=curr.next
            j-=1
        
        end.next = head 
        head = curr.next 
        curr.next = None
        
        return head

    def splitListToParts(self, root, k):
        curr = root
        res = []
        if not root:
            for i in range(k):
                res.append(root)
            return res
        count = 0
        while curr:
            curr=curr.next
            count+=1
        arr = [0]*k
        if k > count:
            for i in range(count):
                arr[i]=1
        else:
            arr=[count//k]*k
            r = count%k
            for i in range(r):
                arr[i]+=1
        # print(arr)
        
        currhead = root
        for l in arr:
            if not l:
                res.append(None)
                continue
            res.append(currhead)
            curr = currhead
            while l>1:
                curr=curr.next
                l-=1
            currhead = curr.next
            curr.next = None

        for i in res:
            printList(i)
        return res

    def oddEvenList(self, head):
        if not head or not head.next:
            return head
        oddcurr= oddhead = head
        evencurr = evenhead = oddhead.next 
        while evencurr and evencurr.next:
            oddcurr.next = evencurr.next
            oddcurr = oddcurr.next
            evencurr.next = oddcurr.next
            evencurr= evencurr.next
        oddcurr.next = evenhead
        return oddhead

    def isPalindrome(self, head):
        stack = []
        curr = head 
        while curr:
            stack.append(curr.val)
            curr=curr.next 
        curr = head
        while curr:
            if curr.val != stack.pop():
                return False
            curr = curr.next 
        return True

    def nextLargeNodes(self, head):
        res = []   
        if not head:
            return res 
        if not head.next:
            res.append(head.val)
            return res
        start = head
        
        while start:
            val = start.val
            end=start.next
            count = 1
            while end and end.val < val:
                end=end.next
                count+=1
            if not end:
                res.append(0)
                start = start.next
                continue
            elif end.val > val:
                val = end.val
                start = end
            else:
                start = start.next

            for i in range(count):
                res.append(val)
        return res

    def findMaxlength(self, nums):
        prefixSum = {0: -1}
        total = 0
        maxlength = 0
        
        for index, value in enumerate(nums):
            if value == 0:
                total -= 1
            else:
                total += 1
            if total not in prefixSum.keys():
                prefixSum[total] = index
            else:
                maxlength = max(maxlength, index-prefixSum[total])        
        return maxlength    

    def leastBricks(self, wall):
        summ = []
        for row  in wall:
            s=0
            rowsum = []
            for nums in row:
                s+=nums
                rowsum.append(s)
            summ.append(rowsum)
        border = max(summ[0])
        d=defaultdict(int)
        for row in summ:
            for i in range(len(row)-1):
                d[row[i]]+=1
        if len(d):
            ret = max(d.values())
        else:
            ret = 0

        return len(wall) - ret
        
    def distributeCandies(self, candies):
        d = defaultdict(int)
        for i in candies:
            d[i]+=1
        sis = len(candies)//2
        return min(sis, len(d.keys()))

    def findLHS(self, nums):
        d = defaultdict(int)
        for i in nums:
            d[i]+=1
        subarraylen = 0
        for i in d:
            temp1 = temp2 = 0
            if d.get(i-1, 0):
                temp1 = d.get(i-1) + d.get(i)
            if d.get(i+1, 0):
                temp2 = d.get(i) + d.get(i+1)
            subarraylen = max(subarraylen, max(temp1, temp2)) 
        return subarraylen

    def findRestaurant(self, list1, list2):
        d = {}
        def createdic(l, m):
            output = []
            for i, v in enumerate(l):
                d[v] = i
            summ = float("inf") 
            for j, v in enumerate(m):
                if v in d:
                    sumidx = d[v]+j
                    if sumidx <= summ:
                        summ=sumidx
                        output.append(v)
            return output

        if len(list1) <= len(list2):
            return createdic(list1, list2)
        else:
            return createdic(list2, list1)

    def getIntersectionNode(self, headA, headB):
        if not headA or not headB:
            return
        d = defaultdict(list) 
        curr = headB
        while curr:
            d[curr.val].append(id(curr))
            curr = curr.next 
        curr = headA
        while curr:
            if curr.val in d:
                temp = d[curr.val]
                if id(curr) in temp:
                    return curr
            curr=curr.next
        return None

    def partition(self, head, x):
        beforehead = Node(0) 
        afterhead = Node(0)
        before = beforehead
        after = afterhead
        curr = head
        while curr:
            if curr.val < x:
                before.next = curr
                before = before.next
            else:
                after.next = curr
                after= after.next
            curr = curr.next
        after.next = None
        before.next = afterhead.next
        return beforehead.next

    def circularArrayLoop(self, nums):
        l = len(nums)
        if l <= 1:
            return False
        for i, n  in enumerate(nums):
            d = []
            idx = i
            while idx < l and nums[idx] > 0:
                d.append(idx)
                prev=idx
                idx = idx+nums[idx]
            if idx >= l:
                idx = idx-l
            if idx in d and len(d)>1:
                return True
            else:
                while nums[idx] < 0 or idx in d:
                    d.append(idx)
                    idx = idx+nums[idx]
                    if idx < 0:
                        idx = l+idx
                if idx in d and len(d)>1:
                    return True    
        return False

    def sortList(self, head):
        start = head 
        
        while start:
            end = start.next
            while end:
                if start.val > end.val:
                    start.val, end.val = end.val, start.val
                end = end.next
            start = start.next 
        
        return head
        

def createLinkedList(arr):
    if not len(arr):
        return 
    for i,v in enumerate(arr):
        temp = Node(v)
        if i==0:
            head = temp
        else:
            curr=head
            while curr.next:
                curr=curr.next
            curr.next = temp 
    return head

def printList(head):
    if not head:
        return
    curr=head
    while curr.next:
        print(curr.val, end="->")
        curr=curr.next
    print(curr.val)
    print("-----------------------") 


def createTree(root, i, n, arr):
    if i < n:
        if arr[i] != None:
            root = TreeNode(arr[i])
            root.left = createTree(root.left, 2*i+1, n, arr)
            root.right = createTree(root.right, 2*i+2, n , arr)
    return root    

    
arr = [5, 2,-5,3,3,3,3]
root = None
i = 0
n = len(arr)
root = createTree(root, i, n, arr)
sol = Solution()
# print(sol.findFrequentTreeSum(root))
# print(sol.rotate([1,2,3,4,5,6,7], 3))
# head = createLinkedList([1,2,3,4,5])
# printList(head)
# printList(sol.rotateRight(head, 2))
# head = createLinkedList([1,2])
# printList(sol.rotateRight(head, 1))

# head = createLinkedList([])
# sol.splitListToParts(head, 5)

# head = createLinkedList([1,2,3,4,5,6])
# printList(sol.oddEvenList(head))

# head = createLinkedList([1,2,2,1])
# print(sol.isPalindrome(head))

# head = createLinkedList([2,2,5])
# print(sol.nextLargeNodes(head))
# print(sol.leastBricks([
#     [1],
#     [1],
#     [1]]))
# print(sol.leastBricks([
#     [1,2,2,1],
#     [3,1,2],
#     [1,3,2],
#     [2,4],
#     [3,1,2],
#     [1,3,1,1]]))


# print(sol.findLHS([1,3,2,2,5,2,3,7]))

# print(sol.findRestaurant(["Shogun", "Tapioca Express", "Burger King", "KFC"],
# ["Piatti", "The Grill at Torrey Pines", "Hungry Hunter Steakhouse", "Shogun"]))


# head = createLinkedList([1,4,3,2,5,2])
# printList(sol.partition(head, 3))


# print(sol.circularArrayLoop([2,-1,1,2,2]))
# print(sol.circularArrayLoop([-2,1,-1,-2,-2]))
# print(sol.circularArrayLoop([-1,2]))
arr = [1,3,3,1,3,1,3,3,2,3,2,2,1,1,1,3,2,2]
head = createLinkedList(arr)
sol.sortList(head)


