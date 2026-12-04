from collections import deque, defaultdict

class TreeNode(object): 
    def __init__(self, val): 
        self.val = val 
        self.left = None 
        self.right = None 


def createBinaryTree(i, arr, node, n):
  if i < n and arr[i] != None:
    node = TreeNode(arr[i])
    node.left =  createBinaryTree( 2*i+1, arr, node.left, n )
    node.right = createBinaryTree( 2*i+2, arr, node.right, n)
  return node


arr = [7,1,5,0,2,4,6]
root = createBinaryTree(0, arr, None, len(arr))

def levelOrderTraversal(root):
   if not root:
      return []
   
   d = deque()
   d.append(root)
   while len(d): 
    l = len(d)
    p = []
    for i in range(l):       
        node = d.popleft()
        p.append(node.val)
        if node.left:
           d.append(node.left)
        if node.right:
           d.append(node.right)
    print(p)


levelOrderTraversal(root)

def inOrdertraversal(root): 
   if not root:
      return None 
   def helper(node):
    if not node:
       return 
    helper(node.left)
    print(node.val, end=" ")
    helper(node.right)

   helper(root)


inOrdertraversal(root)

print("-----------------")

def checkIsBST(root): 
   if not root:
      return True
   prev_value = [float("-inf")]
   def inOrder(node):
      if not node:
        return True
      if not inOrder(node.left):
         return False
      if node.val > prev_value[0]:
        prev_value[0] = node.val
        print(prev_value[0])
      else:
         return False
      return inOrder(node.right)
      
      
   if not inOrder(root):
      return False 
   else:
      return True

print(checkIsBST(root))

# strike price = price of option 
#  stockPrice
from dataclasses import dataclass 



def OptionsExpirationLogic(stockPrice):

    options = [
       {
          "side": "LONG",
          "strikePrice": 103,
          "optionType": "CALL",
          "premium": 2,
          "qty": 1,
       },
       {
          "side": "SHORT",
          "strikePrice": 95,
          "optionType": "CALL",
          "premium": 4,
          "qty": 1,
       },
       {
          "side": "LONG",
          "strikePrice": 103,
          "optionType": "PUT",
          "premium": 2,
          "qty": 1,
        },
        {
           "side": "SHORT",
           "strikePrice": 95,
           "optionType": "PUT",
           "premium": 4,
           "qty": 1,
        },
    ]
    pnl = [] 
    for option in options: 
        side = 1 if option["side"] == "LONG" else -1
        strikePrice = option["strikePrice"]
        qty = option["qty"]
        multiplier = 100
        premium = option["premium"]
        optionType = option["optionType"]

        if optionType == "CALL":
                iv = max(stockPrice - strikePrice, 0) * qty * multiplier
        elif optionType == "PUT":
                iv = max( strikePrice - stockPrice, 0 ) * qty * multiplier 
            
        netPnL = (side * iv) + (-side) * ( premium )
        pnl.append(netPnL)

    return pnl 

def pathSum(root, targetSum): 

    if not root:
       return False
    
    def dfs(node, pathSum, path):
        if node.left == None and node.right == None: 
           if pathSum == targetSum:
              print(path)
              return True
           return False

        left = False 
        right = False
        if node.left:
            left = dfs(node.left, pathSum + node.left.val, path+[node.left.val])
        if node.right: 
           right = dfs(node.right, pathSum + node.right.val, path+[node.right.val])
        return left or right
    

    return dfs(root, root.val, [root.val])




def pathSumII(root, targetSum): 
    if not root:
        return [] 

    paths = []
    def dfs(node, currSum, path): 
        if node.left is None and node.right is None: 
            if currSum == targetSum:
               paths.append(path)
            return 

        if node.left: 
           dfs(node.left, currSum+node.left.val, path + [node.left.val])
        if node.right: 
            dfs(node.right, currSum+node.right.val, path + [node.right.val])
                

    dfs(root, root.val, [root.val])
    return paths


def pathSumIII(root, target): 
    if not root: 
        return None 
    currSum = 0 
    path = []
    paths = []
    count = [0]
    def dfs(node, currSum, path):
        if not node:
            return 0
        if currSum == target: 
            paths.append(path)
            print(paths)
            count[0] += 1
            return 1
        if (node.left is None and node.right is None):
           return 0

        leftCount = 0 
        rightCount = 0

        if node.left: 
            leftCount= (dfs(node.left, currSum+node.left.val, path+[node.left.val]) + 
                    dfs(node.left, currSum, path ))
        if node.right:
            rightCount = (dfs(node.right, currSum+node.right.val, path+[node.right.val]) + 
                    dfs(node.right, currSum, path ))
        return leftCount + rightCount
    
    return (
        dfs(root, currSum + root.val, path+[root.val]) + dfs(root, currSum, path )  
    )


arr = [10,5,-3, 3,2, None,11, 3,-2, None,1]
root = createBinaryTree(0, arr, root, len(arr))
targetSum = 8

print( pathSumIII(root, targetSum))