class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution(object):
    def generateTrees(self, n):
        def generateBST(arr):
            root = None
            for i, val in enumerate(arr):
                curr = TreeNode(val)
                if not root:
                    root = curr
                else:
                    node = root
                    while True:
                        if curr.val > node.val:
                            if node.right is None:
                                node.right = curr
                                break
                            node = node.right
                        else:
                            if node.left is None:
                                node.left = curr
                                break
                            node = node.left
            return root

        def getpermutation(n):
            def dfs(permutation, j, arr1):
                if len(permutation) == len(arr1):
                    result.append(permutation)
                    return
                else:
                    for i in range(0, len(arr1)):
                        if arr1[i] not in permutation:
                            dfs(permutation+[arr1[i]], i+1, arr1)

            arr1=  [i for i in range(1,n+1)]
            result = []
            dfs([],2, arr1)
            return result

        permutation = getpermutation(n)
        print(permutation)
        roots = []
        def convertBSTToArray(root):
            out = []
            def addRoot(root):
                if not root:
                    return
                out.append(root.val)
                addRoot(root.left) 
                addRoot(root.right)
            addRoot(root)
            return out

        arrays = []
        for arr in permutation:
            roots.append(generateBST(arr))
        finalroots = []
        for root in roots:
            convertedArray = convertBSTToArray(root)
            if convertedArray not in arrays:
                finalroots.append(root)
                arrays.append(convertedArray)
        # print(arrays)
        return(finalroots)
        
    def numTrees(self, n):
        count = [0] * (n + 1)
        count[0] = 1

        for i in range(1, n + 1):
            for j in range(0, i):
                count[i] += count[j] * count[i - j - 1]

        return count[n]
        
sol = Solution()
print(sol.generateTrees(3))
print(sol.numTrees(4))

