class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: ListNode
        :type n: int
        :rtype: ListNode
        """
        slow = fast = head
        for i in range(n):
            fast=fast.next
        
        if fast == None:
            return slow.next
        while fast.next!=None:
            print(slow.val, fast.val)
            fast=fast.next
            slow=slow.next 
        slow.next = slow.next.next
        return head

for i in range(10):
    temp = ListNode(i)
    temp.next = None
    if i == 0:
        head = temp
    else:
        curr = head
        while curr.next != None:
            curr = curr.next
        curr.next = temp 



sol = Solution()
head = sol.removeNthFromEnd(head, 3)
curr = head
while curr != None:
    print(f"{curr.val}->")
    curr = curr.next             



            