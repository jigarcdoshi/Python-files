class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution(object):
    def swapPairs(self, head):
        """
        :type head: ListNode
        :type n: int
        :rtype: ListNode
        """
        dummy = ListNode(-1)
        dummy.next = head
        curr = dummy
 
        while curr.next != None and curr.next.next !=None:
            first = curr.next
            second = curr.next.next
            first.next = second.next
            second.next = first
            curr.next = second
            curr = curr.next.next
        return dummy.next



for i in range(11):
    temp = ListNode(i)
    temp.next = None
    if i == 0:
        head = temp
    else:
        curr = head
        while curr.next != None:
            curr = curr.next
        curr.next = temp 

curr = head
while curr != None:
    print(f"{curr.val}->")
    curr = curr.next          
print ( "----------------------")
sol = Solution()
head = sol.swapPairs(head)
curr = head
while curr != None:
    print(f"{curr.val}->")
    curr = curr.next          