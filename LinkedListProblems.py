from collections import deque
class Node(object):
    def __init__(self, val):
        self.val = val
        self.next = None

class Solution(object):
    def skipMDeleteN(self, head, m, n):
        curr = head
        while curr:
            i = 1
            while i<m:
                if not curr:
                    return head
                # print(curr.val)
                curr = curr.next
                i+=1
            j=1
            t=curr.next
            while j<=n:
                if not t:
                    return head
                # print(f"skipping {t.val}")
                curr.next = t.next
                del t
                t=curr.next
                j+=1
            curr = curr.next
        return head


    def deleteAlternate(self, head):
        curr = head
        while curr:
            t=curr.next
            if t:
                curr.next = t.next
                del t
            curr = curr.next
        return head

    def mergeKLists(self, lists):
        idx = 1
        def getmin(heads):
            minV = float("inf")
            idx = None
            for i in range(len(heads)):
                if heads[i]:
                    if heads[i].val < minV:
                        minV=heads[i].val
                        idx = i
            return idx
        finalhead = Node(0)
        finalstart = finalhead
        while True:
            idx = getmin(lists)
            if idx == None:
                break
            finalhead.next = lists[idx]
            lists[idx] = lists[idx].next
            finalhead = finalhead.next
        
        return finalstart.next

    def deleteDuplicate(self, head):
        if not head:
            return None
        dummy = Node(0)
        curr = dummy 
        curr.next = head
        while curr:
            has_dupe = False
            while curr.next and curr.next.next and curr.next.val == curr.next.next.val:
                t = curr.next
                curr.next = curr.next.next
                del t
                has_dupe = True
            if has_dupe:
                t = curr.next
                curr.next = curr.next.next
                del t
            else:
                curr = curr.next
        return dummy.next

    def deleteDuplicates(self, head):
        if not head:
            return None
        dummy = Node(0)
        curr = dummy 
        curr.next = head
        while curr:
            while curr.next and curr.next.next and curr.next.val == curr.next.next.val:
                t = curr.next
                curr.next = curr.next.next
                del t
            curr = curr.next
        return dummy.next

    def hascycle(self, head):
        if not head or not head.next:
            return False
        slow = head.next
        fast = slow.next
        while slow != fast:
            slow = slow.next
            if fast == None or fast.next == None: return False
            fast = fast.next.next
        return True

    def reverseString(self, s):
        j = len(s)-1
        i = 0
        while i < j:
            s[i],s[j] = s[j],s[i]
            i+=1
            j-=1
        return s

    def reverseStr(self, s, k):
        l = len(s)
        mult = l // k
        ret = ""
        idx = 0
        for i in range(mult+1):
            if idx+k < l:
                temp = s[idx:idx+k]
            else:
                temp = s[idx:]
                
            if i % 2 == 0:
                ret = ret + "".join(reversed(temp))
            else:
                ret = ret + temp
            idx = idx+k
        return ret

    def reverseVowels(self, s):
        s = list(s)
        i = 0
        j = len(s)-1
        vowels = ['a','e','i','o','u']
        while i < j:
            if s[i] not in vowels:
                i+=1
            if s[j] not in vowels:
                j-=1
            if s[i] in vowels and s[j] in vowels:
                s[i],s[j] = s[j], s[i]
                i+=1
                j-=1
        return "".join(s)
            
    def reorderList(self, head):
        i = head 
        while i.next and i.next.next:
            j = i
            while j.next.next:
                j=j.next 
            temp = Node(j.next.val)
            j.next = None
            temp2 = i.next
            i.next = temp
            temp.next = temp2
            i = i.next.next
        return head

    def reorderList2(self, head):
        curr = head
        d = deque() 
        while curr:
            d.append(curr)
            curr=curr.next
        head = left = Node(0)
        while len(d):
            left.next = d.popleft()
            right = None
            if len(d):
                right = d.pop()
                right.next = None
            left = left.next
            left.next = right 
            left = right 
        return head.next

    def removeZeroSumConsecutiveNodes(self, head):
        temp = Node(0)
        temp.next = head
        p = temp
        q = p.next 
        r = q.next 
        while q and r:
            p=temp
            if (q.val + r.val) == 0:
                while p.next!=q:
                    p=p.next
                p.next = r.next 
                q = p
                r= q.next
            else:
                q=q.next
                r=r.next
        return temp.next

    def removeZeroSumSublists(self, head):
        d = {}
        temp = Node(0)
        temp.next = head
        pSum = 0
        d[pSum] = temp
        while head:
            pSum += head.val
            if pSum in d:
                curr=d[pSum].next
                tempPSum = pSum 
                while curr!=head:
                    tempPSum += curr.val
                    curr=curr.next 
                    d.pop(tempPSum, None)
                curr=d[pSum]
                curr.next = head.next
            else:
                d[pSum] = head
            head = head.next 
        return temp.next    

    def deleteNode(self, node):
        while node.next:
            node.val = node.next.val
            prev = node
            node = node.next 
        prev.next = None

    def getDecimalValue(self, head):
        bin_s = ""
        curr = head
        
        while curr:
            bin_s += str(curr.val)
            curr = curr.next 
        print(bin_s)
        bin_a = int(bin_s)
        print(bin_a)
        return int(bin_s, 2)

    def reverseBetween(self, head, m, n):
        curr = head
        i=1
        d = deque()
        c=Node(0)
        while curr:
            if i >= m and i <= n:
                temp = Node(curr.val)
                temp.next = None
                d.append(temp)
            if i == n:
                c.next = curr.next
                break
            i+=1    
            curr = curr.next
        j=1
        reversehead = Node(0)
        rcurr = reversehead
        while len(d):
            rcurr.next = d.pop()
            rcurr=rcurr.next
        temp = curr = Node(0)
        curr.next = head
        while j < m: 
            curr = curr.next
            j+=1
        curr.next = reversehead.next
        while curr.next:
            curr=curr.next
        curr.next = c.next

        return temp.next

    def reverseLinkedList(self, head):
        d = deque()
        curr = head 
        while curr:
            temp = Node(curr.val)
            d.append(temp)
            curr = curr.next
        curr = newhead = Node(0)
        while len(d):
            curr.next = d.pop()
            curr = curr.next
        
        return newhead.next

    def reverseLinkedList2(self, head):
        prev = None
        curr = head 
        n = curr.next
        while n:
            curr.next = prev
            prev = curr
            if n:
                curr = n
                n = n.next
        curr.next = prev
        return curr
    
    def removeElements(self, head, val):
        if not head:
            return head 
        temp = prev = Node(0)
        temp.next = head
        prev = temp
        while prev:
            curr = prev.next
            if curr and curr.val == val:
                prev.next = curr.next
            else:    
                prev = prev.next
        return temp.next

    def numComponents(self, head, G):
        if not head:
            return []
        curr = head
        components = 0
        while curr:
            if curr.val in G:
                components += 1
                temp = curr 
                while temp and temp.val in G:
                    temp = temp.next
                curr = temp
            else:
                curr = curr.next
        return components

    def middleNode(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        d = deque()
        curr = head
        while curr:
            d.append(curr)
            curr = curr.next 
        l = len(d)
        return d[l//2]



def createLinkedList(arr):
    head = None
    for i, v in enumerate(arr):
        node = Node(v)
        if not head:
            head = node
        else:
            curr=head
            while curr.next:
                curr=curr.next
            curr.next = node
    return head

def printList(head):
    if not head:
        return None
    curr = head
    while curr.next:
        print(curr.val,end="->")
        curr = curr.next
    print(curr.val)

sol = Solution()
arr = [9,3,7,8,9,10,11,12]
head = createLinkedList(arr)
printList(sol.skipMDeleteN(head, 1, 2))
# arr = [1,2,3,4,5]
# head = createLinkedList(arr)
# printList(head)
# sol = Solution()
# printList(sol.middleNode(head))

# printList(sol.deleteDuplicate(head))
# printList(sol.deleteDuplicates(head))
# sol.skipMDeleteN(head, 1, 1)
# printList(head)
# sol.deleteAlternate(head)
# printList(head)
# lists = [ createLinkedList([1,4,5]), 
#           createLinkedList([1,3,4]),
#           createLinkedList([2,6])
#         ]
# head = sol.mergeKLists(lists)
# printList(head)

# print(sol.reverseStr("abcdefg", 2))
# print(sol.reverseVowels("hello"))
# head = createLinkedList([1,2,3,4])
# printList(sol.reorderList2(head))
# head = createLinkedList([1,2,3,4,5,6])
# printList(sol.removeZeroSumConsecutiveNodes(head))
# printList(sol.removeZeroSumSublists(head))

# head = createLinkedList([1,0,0,1,0,0,1,1,1,0,0,0,0,0,0])
# print(sol.getDecimalValue(head))
# printList(sol.reverseBetween(head, 2, 4))
# printList(sol.reverseLinkedList2(head))
# head = createLinkedList([1,2,6,3,4,5,6])
# printList(sol.removeElements(head, 6))
head = createLinkedList([ 0,1,2,3,4])
G = [0,3,1,4]
print(sol.numComponents(head, G))

