from collections import deque
# Definition for a binary tree node.

class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def createTree(root, n, i, arr):
    if i < n:
        if arr[i] != None:
            root = TreeNode(arr[i])
            root.left = createTree(root.left, n, 2*i+1, arr)
            root.right = createTree(root.right, n, 2*i+2, arr)
    return root


class Codec:

    def serialize(self, root):
        arr = []
        inO = []
        postO =[]

        def inorder(root):
            if not root:
                return
            inorder(root.left)
            inO.append(str(root.val))
            inorder(root.right)    

        def postorder(root):
            if not root:
                return
            postorder(root.left)
            postorder(root.right)
            postO.append(str(root.val))

        inorder(root)
        postorder(root)
        arr = ",".join(inO) + " " + ",".join(postO)
        return arr

    def deserialize(self, data):
        if data == " ":
            return None
        inO, postO = data.split(" ")
        inO = inO.split(",")
        postO = postO.split(",")

        def constructTreeFromPostOrderAndInOrder(postOrder, inOrder):
            def getSubTreePostOrder(postOrder, subTreeInorder):
                subTreePostOrder = []
                for i in range(len(postOrder)-1, -1, -1):
                    if postOrder[i] in subTreeInorder:
                        subTreePostOrder.append(postOrder[i])

                return list(reversed(subTreePostOrder))
            if not len(postOrder):
                return None
            rootval = postOrder[-1]
            root = TreeNode(int(rootval))
            idx = inOrder.index(rootval)

            leftSubTreeInorder = inOrder[:idx]
            leftSubTreePostOrder = getSubTreePostOrder(postOrder, leftSubTreeInorder)
            leftchild = constructTreeFromPostOrderAndInOrder(leftSubTreePostOrder, leftSubTreeInorder)
            if leftchild:
                root.left = leftchild 

            rightSubTreeInOrder = inOrder[idx+1:]
            rightSubTreePostOrder = getSubTreePostOrder(postOrder, rightSubTreeInOrder)
            rightchild = constructTreeFromPostOrderAndInOrder(rightSubTreePostOrder, rightSubTreeInOrder)
            if rightchild:
                root.right = rightchild

            return root

        # print(inO)
        # print(postO)
        return (constructTreeFromPostOrderAndInOrder(postO, inO))


def LevelOrderTraversal2(root):
    if not root:
        return []
    d = deque()
    d.append(root)
    output = []
    level = 0
    while d:
        n = len(d)
        p = []
        for i in range(n):
            node = d.popleft()
            p.append(node.val)
            if node.left:
                d.append(node.left)
            if node.right:
                d.append(node.right)
        output.append(p)
        level+=1
        print(level, "=>", p)
    return output



arr = []
root1 = createTree(None, len(arr), 0, arr )
codec = Codec()
root3 = codec.deserialize(codec.serialize(root1))
LevelOrderTraversal2(root3)