class Node(object):
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None
        self.child = None

class Solution(object):
    def flatten(self, head):
        res = []
        if not head:
            return res
        
        def helper(h):
            if not h:
                return 
            else:
                res.append(h.val)
                if h.child:
                    helper(h.child)
                if h.next:
                    helper(h.next)

        helper(head)
        return createDoublyList(res)        

def createDoublyList(arr):
    head = None
    for i, v in enumerate(arr):
        if v is None:
            continue
        temp = Node(v)
        if not head:
            head = temp
        else:
            curr = head   
            while curr.next: 
                curr = curr.next
            curr.next = temp
            temp.prev = curr
    return head
            
def printDoublyList(head):
    curr = head 
    while curr.next:
        print(curr.val , end="->")
        curr = curr.next
    print(curr.val)


array = [ [1,2,3,4,5,6], 
        [None,None,7,8,9,10],
        [None,11,12]
      ]

arrheads = []
head = None
for i, arr in enumerate(array):
    if i == 0:
        head = createDoublyList(arr)
        arrheads.append(head)
    else:
        newhead = createDoublyList(arr)
        currhead = arrheads.pop()
        j=0
        while arr[j] is None:
            currhead = currhead.next
            j+=1
        currhead.child = newhead
        arrheads.append(newhead)

printDoublyList(head)

sol = Solution()
sol.flatten(head)