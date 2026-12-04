

from collections import defaultdict
class Node(object):
    def __init__(self):
        children=defaultdict(Node)
        endshere = False
        children["."] = 1

class wordDictionary(object):
    def __init__(self):
        self.root = Node()

    def addWord(self, word):
        curr = self.root
        for l in word:
            if l not in curr.children:
                curr.children[l] = Node()
            curr = curr.children[l]
        curr.endshere = True

    def search(self, word):
        def dfs(j, root):
            curr = root
            for i in range(j, len(word)):
                if word[i] == ".":
                    for child in curr.children.values():
                        if dfs(i+1, child):
                            return True
                    return False
                else:
                    if word[i] not in curr.children:
                        return False 
                    curr = curr.children[word[i]]
            return curr.endshere
        dfs(0, self.root)                




class TrieNode(object):
    def __init__(self):
        self.children = defaultdict(TrieNode)
        self.end_here = False

class Trie(object):
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        curr = self.root
        for l in word:
            if l not in curr.children:
                curr.children[l] = TrieNode()
            curr = curr.children[l]
        curr.end_here = True

    def search(self, word, startsWith = False):
        curr = self.root
        for l in word: 
            if l not in curr.children:
                return False
            else:
                curr = curr.children[l]
        if startsWith:
            return True
        return curr.end_here
    
    def startsWith(self, word):
        return self.search(word, startsWith=True)


trie = Trie()
trie.insert("apple");
print(trie.search("apple")) 
# return True
print(trie.search("app"))
#  return False
print(trie.startsWith("app"))
# // return True
trie.insert("app")
print(trie.search("app"))

# // return True




def replaceWords(dictionary, sentence):
    result=[]
    lst = sentence.split(" ")
    print(lst)
    for word in lst:
        print(word)
        new_word = word
        for i in range(1, len(word)):
            if word[:i] in dictionary:
                new_word = word[:i]
        result.append(new_word)
    return " ".join(result)


dictionary = ["cat","bat","rat"]
sentence = "the cattle was rattled by the battery"
print(replaceWords(dictionary, sentence))


def longestWord(words):
    sorted_words = sorted(words)
    print(sorted_words)
    sorted_words = sorted(sorted_words, key= lambda x: len(x) )
    print(sorted_words)

    maxword = ""

    root = TrieNode()
    for word in sorted_words:
        curr = root
        count = 0
        for l in word:
            if l not in curr.children:
                curr.children[l] = TrieNode()
            if l in curr.children:
                if curr.end_here:
                    count+=1 
            curr = curr.children[l]
        curr.end_here = True
        if len(word)-count == 1:
            if len(word) > len(maxword):
                maxword = word
                
    print(maxword)

longestWord(["a","b", "banana","app","appl","ap","apply","apple"])


def combinations(num, k):

    nums = []
    for i in range(1, num+1):
        nums.append(i)

    def helper(i, curr_path):
        if len(curr_path) == k: 
            print(curr_path)
            return
        else:
            for j in range(i, len(nums)):
                helper(j+1, curr_path+[nums[j]])
    
    helper(0,[])

combinations(4, 2)


def combinationSum2(candidates, target):

    depth = len(candidates)
    res = [[i] for i in candidates if i==target ]

    def dfs(i, curr_combination, depth):
        if len(curr_combination) == depth:
            
            if sum(curr_combination) == target:
                res.append(curr_combination)
        else: 
            for j in range(i, len(candidates)):
                dfs(j+1, curr_combination+[j], depth)

    for d in range(2, depth):
        dfs(0, [], d)

    print(res)

candidates = [10,1,2,7,6,1,5]
target = 8
combinationSum2([10,1,2,7,6,1,5], target)


'''
    100: 0, 4, 
    -23 : 1,2 
    ...
    '''

from collections import deque

def minJumps(arr):
    d = defaultdict(list)
    for i, v in enumerate(arr):
        d[v].append(i)

    visited = [0 for _ in range(len(arr))]
    q = deque()

    q.append(0)
    visited[0] = True
    move_count = 0
    
    while len(q):
        l = len(q)
        for _ in range(l):
            curr_idx = q.popleft()
            if curr_idx == len(arr)-1:
                return move_count
            if arr[curr_idx] in d: 
                indexes = d[arr[curr_idx]]
                for i in indexes:
                    if not visited[i]:
                        visited[i] = True
                        q.append(i)
            if curr_idx-1 > 0 and not visited[curr_idx-1]:
                visited[curr_idx-1] = True
                q.append(curr_idx-1)
            if curr_idx+1 < len(arr) and not visited[curr_idx+1]:
                visited[curr_idx+1] = True
                q.append(curr_idx+1)
        
        move_count +=1 

    return move_count


print(minJumps([100,-23,-23,404,100,23,23,23,3,404]))


s = "0123456789"
print("0" in s)


def basicCalculator(s):

    operator = ["+","-", "/", "*"]
    operand = ["0","1","2","3","4", "5", "6", "7", "8", "9"]

    def evaluate(expr):
        expression = [(o in expr) for o in operator]
        if any(expression):
            for i, v in enumerate(expr):
                if v in operator:
                    p = evaluate(expr[:i])
                    q = evaluate(expr[i+1:])
                    if v == "+":
                        return p+q
                    if v == "-":
                        return p-q
                    if v == "*":
                        return p*q
                    if v == "/":
                        return p/q
                    break
        else:
            return int(expr)

    print(evaluate(s))        

basicCalculator("1+20-5")


def diff_ways_to_evaluate_expression(input):
    result = []
    operators = "+-*"
    def helper(inp):
        expression = [(o in inp) for o in operators]
        temp = []
        if any(expression):
            for i, v in enumerate(inp):
                if v in operators:
                    for p in helper(inp[:i]):
                        for q  in helper(inp[i+1:]):
                            if v == '*':
                                temp.append(p*q)
                            if v == "+":
                                temp.append(p+q)
                            if v == "-":
                                temp.append(p-q)
            # print(temp)
        else:
            temp.append(int(inp))
        # print(temp)
        return temp 
    result = helper(input)
    print(result)
    return result

diff_ways_to_evaluate_expression("1+2*3")


def shortestSubArrayWithSum(nums, k):

    d = deque()
    l = 0 
    r = l
    min_len = float("inf")
    while r < len(nums):
        prefix_sum = sum(nums[0:r+1]) 
        while len(d) and prefix_sum < d[-1][0]:
            d.pop()
        d.append((prefix_sum, r))
        if prefix_sum >= k:
            while prefix_sum-d[0][0] >= k:
                value,i = d.popleft()
                l = d[0][1]
            min_len = min(min_len, r-l+1)
        r = r+1
    return min_len

print(shortestSubArrayWithSum([84,-37,32,40,95], 167))
print(shortestSubArrayWithSum([2,-1, 2], 3))
print(shortestSubArrayWithSum([2,7,3,-8,4,10], 12))


def maxSumBST(root):

    if not root: 
        return 0
    summ = [0]

    def maxSumBST_helper(node):
        if not node:
            return (-1, -1, 0, True)
        if not node.left and not node.right:
            return (-1, -1, node.val, True)
        lmin, lmax, lsum, isBstL = maxSumBST_helper(node.left)
        rmin, rmax, rsum, isBstR = maxSumBST_helper(node.right)
        thisSum = lsum + rsum + node.val
        isBst = False
        if isBstL and isBstR: 
            if lmax < node.val and rmin > node.val: 
                isBst=True
                summ[0] = max(summ[0], thisSum)
        return (min(lmin, node.val), max(node.val, rmax) , thisSum, isBst)

    maxSumBST_helper(root)
    return summ[0]

def verticalOrderTraversal(root):

    d = defaultdict(list)

    def dfs(node, idx):
        if not node:
            return
        d[idx].append(node)
        dfs(node.left, idx-1)
        dfs(node.right, idx+1)
        
    dfs(root, 0)
    print(d)

class Node(object):
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        # self.next = next

def createTree(root, n, i, arr):
    if i < n:
        if arr[i] != None:
            root = Node(arr[i])
            root.left = createTree(root.left, n, 2*i+1, arr)
            root.right = createTree(root.right, n, 2*i+2, arr)
    return root

def serialize(root): 
    if not root:
        return ""

    def dfs(node):
        if not node:
            return ""
        
        l = "L(" + dfs(node.left) + ")"
        r = "R(" + dfs(node.right) + ")"
        return l+"N("+str(node.val) +")"+r

    s = dfs(root)
    print(s)


from heapq import heapify, heappush, heappop

def closestKValues(root, target, k):
    if not root:
        return None
    h = []
    heapify(h)

    def dfs(node):
        if not node:
            return 
        dfs(node.left)
        print("processing node")
        print(node.val)

        if len(h) < k:
            heappush(h, (abs(target-node.val)*-1, node.val) )
        else:
            top, val = h[0]
            curr_diff = abs(target-node.val)
            if top*(-1) > curr_diff: 
                heappop(h)
                heappush(h, ((curr_diff)*(-1), node.val))
        dfs(node.right)
    dfs(root)
    while len(h):
        print(heappop(h))



def isLinkedListinTree(root, head):

    if not head:
        return True
    if head and not root:
        return False

    def preOrder(node, head):
        if not head:
            return True
        if head and not node:
            return False
        return head.val == node.val and \
            ( preOrder(node.left, head.next) or preOrder(node.right, head.next))
    
    if preOrder(root, head):
        return True
    else:
        return isLinkedListinTree(root.left, head) or isLinkedListinTree(root.right, head) 


def maxProduct(root):

    totalsum = [0]

    def postOrder(node):
        if not node:
            return
        postOrder(node.left)
        postOrder(node.right)
        totalsum[0] += node.val

    
    postOrder(root)
    print(totalsum[0])

    maxSum = [float("-inf")]
    def postOrder2(node):
        if not node:
            return 0
        lsum = postOrder2(node.left)
        rsum = postOrder2(node.right)
        treeSum = lsum + rsum + node.val
        val1 = treeSum * (totalsum[0]-treeSum)
        val2 = lsum * (totalsum[0]-lsum)
        val3 = rsum * (totalsum[0]-rsum)
        maxSum.append(max(val1, val2, val3))
        return node.val
        
    postOrder2(root)
    print(maxSum)
    return max(maxSum)



def getMaxLen(nums):

    arr = []
    def productarr( arr):
        p = 1 
        for i in arr: 
            p=p*i
        return p 
    max_len = 0 
    
    for i,v  in enumerate(nums): 
        if v ==  0: 
            arr = []
        else: 
            arr.append(v)
            product = productarr(arr)
            if product > 0: 
                max_len = max(max_len, len(arr))
            else: 
                l = 0 
                r = len(arr)-1
                while arr[l] > 0:
                    l = l+1 
                diffl = l+1
                while arr[r] > 0: 
                    r = r-1
                diffr = len(arr)-r
                mindiff = min(diffl, diffr)
                max_len = max(max_len, len(arr)-mindiff)
    return max_len
    


def boundaryoftree(root):
    output = []
    if not root:
        return output
    leafNodes = []
    leftboundary = []
    rightboundary = []
    def getleafNodes(root):
        if not root:
            return
        if root.left:
            getleafNodes(root.left)
        if root.left == None and root.right == None:
            output.append(root.val)
        if root.right:
            getleafNodes(root.right)

    def getLeftBoundary(root):
        if not root:
            return
        if root.left:
            output.append(root.val)
            getLeftBoundary(root.left)
        elif root.right:
            output.append(root.val)
            getLeftBoundary(root.right)
    
    def getRightBoundary(root):
        if not root:
            return
        if root.right:
            getRightBoundary(root.right)
            output.append(root.val)
        elif root.left:
            getRightBoundary(root.left)
            output.append(root.val)
    
    output.append(root.val)
    getLeftBoundary(root.left)
    getleafNodes(root.left)
    getleafNodes(root.right)
    getRightBoundary(root.right)
    
    return output



def minSizeSubArray(nums, target):

    s = 0 
    min_len = len(nums)+1
    for e in range(len(nums)):
        curr_sum = sum(nums[s:e+1])
        while curr_sum >= target:
            if curr_sum == target:
                min_len = min(min_len, e-s+1)
            else:
                curr_sum = curr_sum-nums[s]
                s=s+1
            

    return 0 if min_len == len(nums)+1 else min_len



arr =  [2,3,1,2,4,3]
print(minSizeSubArray(arr, 7))
# print(getMaxLen([-1,2]))
arr = [1,2,11,3,4,6,7, None, None, 5, None, None, None, None, None, None, None, None, None, 8,9 ]
root = None
n = len(arr)
i = 0
root = createTree(root, n, i, arr)

print(boundaryoftree(root))

# print(maxProduct(root))

# closestKValues(root, 3.71, 2)

# serialize(root)