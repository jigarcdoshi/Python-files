class Solution(object):
    def copyRandomList(self, head):
        """
        :type head: Node
        :rtype: Node
        """
        if not head:
            return None
        curr = head
        p = []
        while curr:
            node = Node(curr.val)
            p.append(node)
            curr = curr.next
        curr = head    
        for node in p:
            if curr.random:
                node.random = p[curr.random]
        
        return p[0]



sol = Solution()
sol.copyRandomList([[7,None],[13,0],[11,4],[10,2],[1,0]])