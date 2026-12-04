class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution(object):
    def mergeTwoLists(self, l1, l2):
        if not l1:
            return l2
        if not l2:
            return l1
        if l1.val < l2.val:
            l1.next = self.mergeTwoLists(l1.next, l2)
            return l1
        else:
            l2.next = self.mergeTwoLists(l1, l2.next)
            return l2



lists = [[1,2,4],[1,3,4]]
linkedlists = []

for i,l in enumerate(lists): 
    for j,v in enumerate(l):
        temp1= ListNode(v)
        temp1.next = None
        if j == 0:
            linkedlists.append(temp1)
        else:
            curr = linkedlists[i]
            while curr.next != None:
                curr = curr.next
            curr.next = temp1

l1 = linkedlists[0]
l2 = linkedlists[1]

curr = l1
while curr != None:
    print(curr.val)
    curr = curr.next

curr = l2
while curr != None:
    print(curr.val)
    curr = curr.next
print( "------------------")
sol = Solution()
l3 = sol.mergeTwoLists(l1,l2)
curr = l2
while curr != None:
    print(curr.val)
    curr = curr.next