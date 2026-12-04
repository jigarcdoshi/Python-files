
from collections import defaultdict

class Node(object):
    def __init__(self, val = None, next = None):
        self.val = val
        self.next = next

def printList(head):
    if not head:
        return 
    curr = head
    if hasattr(curr, "prev"):
        endstr = "<-->"
    else:
        endstr = "->"
    while curr.next:
        print(curr.val, end=endstr)
        curr=curr.next
    print(curr.val)

def createLinkedList(arr):
    head = None
    for i, v in enumerate(arr):
        node = Node(v)
        if i==0:
            head = node
        else:
            curr = head
            while curr.next != None:
                curr= curr.next
            curr.next = node
    
    printList(head)
    return head

class MultiLayerLLNode(object):
    def __init__(self, val=0, prev=None, next=None, child=None):
        self.val = val 
        self.prev = prev
        self.next = next 
        self.child = child

def createDoublyLinkedList(arr):
    head = None
    for i,v in enumerate(arr):
        if v == None:
            continue
        if not head:
            head = MultiLayerLLNode(v, None, None, None)
        else:
            curr= head 
            while curr.next:
                curr=curr.next
            curr.next = MultiLayerLLNode(v, curr, None, None )
    return head

def createMuliLayerList(arrlist):
    heads = []
    for i, arr in enumerate(arrlist):
        newhead = createDoublyLinkedList(arr)
        printList(newhead)
        if i != 0:
            currhead = heads.pop()
            j = 0
            while arr[j]==None:
                currhead=currhead.next
                j=j+1
            currhead.child = newhead
        heads.append(newhead)
        if i==0:
            starthead = newhead
    return starthead
            
def flatten(head):
    if not head:
        return 
    res = []
    def dfs(node):
        if not node:
            return
        res.append(str(node.val))
        if node.child:
            dfs(node.child)
        if node.next:
            dfs(node.next)
    dfs(head)
    return "->".join(res)


array = [[1,2,3,4,5,6], [None,None,7,8,9,10],[None,11,12]]
head = createMuliLayerList(array)
print(flatten(head))


def getDecimalValue(head):
    if not head:
        return 0
    curr = head
    result = 0 
    while curr:
        result = (result << 1) | curr.val
        print(result)
        curr = curr.next
    return result

def deleteNode(head, m, n):
    currM = head
    temp = n
    cont = True
    while cont:
        for i in range(1,m):
            if not currM:
                cont = False
                break
            currM= currM.next
            printList(currM)
        currN = currM.next
        for j in range(n):
            if not currN:
                cont = False
                break
            currM.next = currN.next
            del currN
            currN = currM.next
        printList(currM)
        currM = currM.next
    return head

def deleteNodes(head, m, n):
    curr = head 
    count = 0
    while curr:
        count+=1 
        if count == m:
            count = 0
            while count < n and curr.next != None:
                curr.next = curr.next.next
                count+=1
            count = 0
        curr = curr.next
    return head

def middleNode(head):
    if not head:
        return None
    if head and not head.next:
        return head
    p = head
    q = head.next
    while q:
        p= p.next
        q=q.next.next
        if q and q.next == None:
            return p.next
    return p

def reverseLinkedList(head):
    curr = head
    prev = None
    next = curr.next
    while next:
        curr.next = prev
        prev = curr
        if next:
            curr = next
            next = curr.next
    curr.next = prev
    head = curr
    return head

def mergeTwoLists(l1, l2):
    p = l1 
    q = l2
    l3 = Node(-1)
    curr = l3
    while p and q:
        if p.val < q.val:
            newNode = Node(p.val)
            p = p.next
        else:
            newNode = Node(q.val)
            q = q.next
        curr.next = newNode
        curr = curr.next
        
    temp = p if p else q
    
    while temp:
        newNode = Node(temp.val)
        temp=temp.next
        curr.next = newNode
        curr = curr.next
    
    return l3.next
        
def deleteDuplicates(head):
    if not head:
        return None
    prev = head
    curr = head.next
    while curr:
        if curr.val == prev.val:
            prev.next = curr.next
            curr.next = None
            curr = prev.next
        else:
            prev = curr
            curr = curr.next
    return head

def getIntersectionNode(head1, head2):
    if not head1 or not head2:
        return None 
    d = defaultdict(Node)
    curr1 = head1
    curr2  = head2
    while curr1 or curr2:
        if curr1:
            if curr1 not in d:
                d[curr1] = True
            else:
                return curr1

        if curr2:
            if curr2 not in d:
                d[curr2] = True
            else:
                return curr2
        curr1=curr1.next
        curr2=curr2.next
    return None

class MaxStack(object):
    
    def __init__(self):
        """
        initialize your data structure here.
        """
        self.head = None
        self.max = None

    def updateMax(self):
        self.max =  Node(float("-inf"))
        if not self.head:
            return None
        curr = self.head
        while curr:
            if curr.val > self.max.val:
                self.max = curr
            curr = curr.next
        

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        curr = Node(x)
        if self.head == None:
            self.head = Node(x)
        else:
            curr = Node(x, self.head)
            self.head = curr
        if curr.val > self.max.val:
            self.max = curr


    def pop(self):
        """
        :rtype: int
        """
        top = self.head
        self.head = top.next
        if top == self.max:
            self.updateMax()
        return top.val
        

    def top(self):
        """
        :rtype: int
        """
        return self.head.val
        

    def peekMax(self):
        """
        :rtype: int
        """
        if self.max: 
            return self.max.val
        return 0

    def popMax(self):
        """
        :rtype: int
        """
        if self.head.val == self.max.val:
            return self.pop()
        else:
            curr= self.head    
            while curr.next != self.max:
                curr = curr.next
            curr.next = self.max.next
        
        prevMax = self.max.val
        self.updateMax()
        return prevMax

def isPalindromeLinkedList(head):
    #Doing it in place without using extra memory 

    def compareList(head1, head2):
        print("comparing")
        printList(head1)
        printList(head2)
        if (head1 and not head2) or (not head1 and head2):
            return False
        return head1.val == head2.val and compareList(head1.next, head2.next)

    def getSplitNode(head):
        p = head
        q = head 
        while q and q.next:
            p=p.next
            if q and q.next:
                q = q.next.next
        
        print("split here !")
        if not q:
            printList(p)
            return p
        if not q.next:
            printList(p.next)
            return p.next
    
    def reverseList(head):
        curr = head 
        prev = None
        next = curr.next 
        while next:
            curr.next = prev 
            prev = curr 
            if next:
                curr = next 
                next = curr.next
        curr.next = prev 
        head = curr
        print("reverselist")
        printList(head) 
        return head 

    return compareList(head, reverseList(getSplitNode(head)))

def isCircular(head):
    if not head or not head.next:
        return False
    slow = head 
    fast = head.next
    while slow and slow != fast:
        if fast is None or fast.next is None:
            return False
        slow=slow.next
        fast = fast.next.next
    return True

def removeElements(head, val):
    if not head:
        return None
    dummy = Node(-1, head)
    prev = dummy
    curr = head 
    while curr:
        if curr.val == val:
            prev.next = curr.next 
        else:
            prev = prev.next
        curr= curr.next
    return dummy.next

def printImmutableLinkedList(head):
    if head:
        printImmutableLinkedList(head.getNext())
        head.printValue()

def mergeInBetween(list1, a, b, list2):
    curr = list2
    while curr.next:
        curr=curr.next
    endl2 = curr
    temp = list1
    for i in range(b+1):
        if i == a-1:
            node1 = temp
        if i == b:
            node2 = temp.next
        temp = temp.next
    
    node1.next = list1
    endl2.next = node2 
    return list1

def deleteDuplicatesUnsorted(head):
    if not head:
        return None
    d = defaultdict(int)
    # traverse Linklist and create dictionary
    curr = head
    while curr:
        d[curr.val]+=1
        curr = curr.next

    #create a dummy in case list becomes empty 
    dummy = Node(-1, head)
    #use prev pointer to point curr.next to skip element
    #traverse list and check dictionary
    prev = dummy
    curr = head 
    while curr:
        if d[curr.val] > 1:
            prev.next = curr.next 
        else:
            prev = curr 
        curr=curr.next
    return dummy.next

def swapNodes(head, k):
    curr = head
    i=0
    s = []
    while curr:
        i+=1
        if i == k:
            node1 = curr
        s.append(curr)
        curr=curr.next
    node2 = s[-k]
    node1.val, node2.val = node2.val, node1.val 
    return head

def plusOne(head):
    sentinel = Node(0, head)
    curr = sentinel
    while curr:
        if curr.val != 9:
            notnine = curr
        curr=curr.next 
    notnine.val+=1
    curr = notnine.next
    while curr:
        curr.val = 0
        curr=curr.next
    if sentinel.val:
        return sentinel
    else:
        return sentinel.next

def nextLargerNodes(head):
    if not head:
        return None
    curr = head
    valuetoset = 0
    s = [curr]
    result = []
    while curr:
        p = curr.next
        while p and p.val < curr.val:
            s.append(curr)
            p=p.next
        if not p:
            valuetoset=0
        else:
            valuetoset= p.val
        while len(s):
            s.pop()
            result.append(valuetoset)
        curr = p
    print(result)
    return head

def numComponents(head, nums):
    G = set(nums)
    if not head or not nums:
        return 0
    curr = head
    started = False
    count = 0
    while curr:
        if curr.val in G:
            if not started:
                count = count+1 
                started = True
        else:
            started = False
    return count

def oddEvenLinkedList(head):
    oddcurr = head
    startevencurr = None
    evencurr = None
    if head.next:
        startevencurr=head.next 
        evencurr = head.next

    while oddcurr and evencurr:
        oddcurr.next = evencurr.next
        if oddcurr.next:
            evencurr.next = oddcurr.next.next
        else:
            break
        oddcurr=oddcurr.next
        evencurr=evencurr.next
    oddcurr.next = startevencurr
    return head


arr = [1,2,3,4,5]
head = createLinkedList(arr)
printList(oddEvenLinkedList(head))

printList(nextLargerNodes(head))

printList(swapNodes(head, 5))
printList(removeElements(head, 6))
isPalindromeLinkedList(head)
printList(deleteDuplicates(head))
# printList(middleNode(head))
arr2 = [2]
head2 = createLinkedList(arr2)

printList(mergeTwoLists(head, head2))


printList(reverseLinkedList(head))

# printList(deleteNodes(head, 1, 2))



# result = 10
# print( result << 1)
# getDecimalValue(head)
