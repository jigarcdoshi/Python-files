from collections import deque

class Node(object):
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children

class Solution(object):
    def levelOrder(self, root):
        if not root:
            return []
        d = deque()
        d.append(root)
        output = [[root.val]]
        while len(d):
            l = len(d)
            children=[]
            for i in range(l):
                temp = d.popleft()
                if temp.children:
                    for j in temp.children:
                        d.append(j)
                        children.append(j.val)
            if len(children):
                output.append(children)
        return output


    def maxDepth(self, root):
        if not root:
            return 0
        d = deque()
        d.append((root, 1))
        maxD=0
        while len(d):
            curr, l = d.popleft()
            maxD = max(maxD, l)
            if curr.children:
                for i in curr.children:
                    d.append((i,l+1))
        return maxD      

def createNaryTree(arr):
    root = None
    d = deque()
    i = 0
    while i < len(arr):
        if arr[i]:
            d.append(Node(arr[i]))
        if arr[i] == None:
            temp = d.popleft()
            print("For Parent ", temp.val)
            if root == None:
                root=temp
            j=i+1
            while j < len(arr) and arr[j] != None:
                print("Adding child", arr[j])
                tempChild = Node(arr[j])
                if temp.children:
                    temp.children.append(tempChild)
                else:
                    temp.children=[tempChild]
                d.append(tempChild)
                j=j+1
            i = j-1
        i=i+1    
    return root

arr = [1,None,2,3,4,5,None,None,6,7,None,8,None,9,10,None,None,11,None,12,None,13,None,None,14]
root = createNaryTree(arr)
sol = Solution()
print(sol.levelOrder(root))
print(sol.maxDepth(root))
