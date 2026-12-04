from collections import Counter
from collections import defaultdict
from collections import deque


class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def anagram(s, p):
    
    res = [] 
    #edge cases 
    if len(s) < len(p):
        return res
    if s == p:
        return [0]

    dp = defaultdict(int)
    ds = defaultdict(int)

    for i in p:
        dp[i]+=1 
    l = 0 
    r = len(p)
    for i in range(len(p)-1):
        ds[s[i]]+=1
   
    while r <= len(s)-len(p):
        ds[s[r-1]]+=1
        if dp == ds:
            res.append(l)
        ds[l]-=1
        if not ds[l]:
            del ds[s[l]]
        l+=1 
        r+=1
    return res


def shortestBridge(A):
    rows = len(A)
    cols = len(A[0])
    s1 = set()
    s2 = set()

    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]

    def flood_fill(s, A, r, c, rows, cols):
        s.add((r,c))
        for i in range(4):
            rr = r+dr[i]
            cc = c+dc[i]
            if rr < 0 or cc < 0 or rr >=rows or cc>=cols:
                continue
            if not A[rr][cc] or (rr,cc) in s:
                continue
            flood_fill(s, A, rr, cc, rows, cols)
        
        
    for r in range(rows):
        for c in range(cols):
            if A[r][c] == 0:
                continue
            if not len(s1):
                flood_fill(s1, A, r, c, rows, cols)
            elif not len(s2) and (r,c) not in s1:
                flood_fill(s2, A, r, c, rows, cols)
    
    ans = float("inf")
    # print(s1)
    # print(s2)

    for i in s1:
        for j in s2:
            dist = (abs(i[0] - j[0]) + abs(i[1]-j[1])) -1
            ans = min(ans, dist)
    return ans 

A = [[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]]
# print(shortestBridge(A))

# def canPartition(nums):
#     l = len(nums)
#     result = []
#     allCombinations = []
#     k = sum(nums) 
#     # if k %2 !=0:
#     #     return len(result) 

#     def combinations(combination, j, target, l, d):    
#         temp = sum(combination)
#         if len(combination) == d:
#             allCombinations.append(combination)
#         if temp > target:
#             return
#         if temp == target:
#             result.append(combination)
#             return
#         else:
#             for i in range(j, l):
#                 combinations(combination+[nums[i]], i+1, target, l, d+1)

#     target = k//2
#     for i in range(l):
#         for d in range(1,l+1):
#             combinations([nums[i]], i+1, target, l, d)

#     print(allCombinations)
#     print(result)



def canPartition(nums):
    totalsum = sum(nums)
    if totalsum %2 != 0:
        return False
    totalsum = totalsum//2 

    dp = [ [0 for _ in range(totalsum+1) ] for i in range(len(nums)+1) ]
    for i in range(len(nums)):
        dp[i][0] = 1
    # dp[0][nums[0]] = 1 

    for i in range(1, len(nums)+1):
        for j in range(1, totalsum+1):
            if j < nums[i-1]:
                dp[i][j] = dp[i-1][j]
            else:
                dp[i][j] = dp[i-1][j] or dp[i-1][j-nums[i-1]]

    # print(dp)
    return dp[-1][-1]

print(canPartition([1,2,3,5,3]))


def validpalindrome(s):
    res = False
    l = 0 
    r = len(s)-1
    invalidCount = 0 
    while l <= r:
        if s[l] != s[r]:
            s1 = s[l+1:r+1]
            s2 = s[l:r]
            return s1==s1[::-1] or s2==s2[::-1]
        l+=1 
        r-=1 
    return True

def kSmallestIndex(root, k):
    if not root:
        return False
    arr = [0]*2 
    def inorder(node):
        if not node:
            return 
        inorder(node.left)
        if arr[0] == k-1:
            arr[0] = k
            arr[1] = node.val
            return
        else:
            arr[0] += 1             
        inorder(node.right)
    inorder(root)
    print(arr)
    return arr[1]

def continuousSubArraySum(nums, k):
    nums = [23,2,4,6,7]
    l = len(nums)
    if sum(nums)%k == 0:
        return True
    #prefix Sum Dictionary
    d = defaultdict(int) 
    d[-1] = 0 
    for i in range(l):
        d[i] = d[i-1]+nums[i]

    #Dynamic programing matrix
    dp = [ [0 for c in range(l)] for r in range(l) ]
    
    for i in range(0,l):
        for j in range(i,l):
            dp[i][j] = d[j]-d[i-1]
            if dp[i][j]%k == 0 and i!=j:
                return True
    print(dp)    

    return False
    
print(continuousSubArraySum([23,2,4,6,7], 6))


def alienDictionary(words, order):
    d = defaultdict(int)
    for i, v in enumerate(order):
        d[v] = i
    def helper(s1, s2):
        l1 = len(s1)
        l2 = len(s2)
        for i in range(max(l1,l2)):
            if i >= l1 and i < l2:
                return True
            elif i >= l2 and i < l1:
                return False
            else:
                if d[s1[i]] < d[s2[i]]:
                    return True
                if d[s1[i]] > d[s2[i]]:
                    return False
                
        return True

    for i in range(len(words)-1):
        if not helper(words[i], words[i+1]):
            return False
    return True      

words = ["hello","leetcode"]
order = "hlabcdefgijkmnopqrstuvwxyz"
print(alienDictionary(words = ["apple","app"], order = "worldabcefghijkmnpqstuvxyz"))

#TODO remaining 10 and 11 

def intervalIntersection(A, B):
    intersection = []
    for i in A:
        for j in B:
            if (j[0] > i[1]) or (i[0] > j[1]):
                continue
            else:
                intersection.append([max(i[0], j[0]), min(i[1],j[1])])
    print(intersection)

# intervalIntersection( A = [[0,2],[5,10],[13,23],[24,25]], B = [[1,5],[8,12],[15,24],[25,26]] )

def addString(num1, num2):
    num1  = list(num1[::-1])
    num2  = list(num2[::-1])

    l1 = len(num1)
    l2 = len(num2)
    maxl = max(l1, l2)
    carry = 0 
    strAns = []
    for i in range(maxl):
        if i >= l1:
            num1.append("0")
        if i >= l2:
            num2.append("0")
        tempSum = ( carry + int(num1[i]) + int(num2[i]) )
        if  tempSum > 9:
            carry = 1
        else:
            carry = 0
        digit = tempSum % 10
        strAns.append(str(digit))
    strAns = reversed(strAns)

    return "".join(strAns)    
    
num1 = "12345677"
num2 = "736484940"

print(addString(num1, num2))

def lowestCommonAncestor(root, p, q):
    if root in [None, p, q]:
        return root
    l = lowestCommonAncestor(root.left, p, q)
    r = lowestCommonAncestor(root.right, p, q)
    return root if (l and r) else (l or r)

def createTree(arr, root, i, n):
    if i < n:
        if arr[i] != None:
            root = TreeNode(arr[i])
            root.left = createTree( arr, root.left, (2*i)+1, n)
            root.right = createTree( arr, root.right, (2*i)+2, n)
    return root

def levelOrderTraversal(root):
    if not root:
        return None
    d = deque()
    # d1 = deque()
    d.append(root)
    # d1.append(root.val)
    while d:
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

arr = [3,5,1,6,2,0,8,None,None,7,4]
i = 0
n = len(arr)
root = None 
root = createTree(arr, root, i, n)
levelOrderTraversal(root)

def heightOfBinaryTree(root):
    if not root:
        return 0
    else:
        return 1+max(heightOfBinaryTree(root.left), heightOfBinaryTree(root.right))

print(heightOfBinaryTree(root))

def smallestSubTreeWithDeepestNodes(root):
    def helper(root):
        if not root:
            return [0, root]
        left = helper(root.left)
        right = helper(root.right)
        if left[0] > right[0]:
            return [left[0]+1, left[1]]
        elif left[0] < right[0]:
            return [right[0]+1, right[1]]
        else:
            [left[0]+1, root]
    return helper(root)[1]

def binaryTreePaths(root):
    paths = []
    def dfs(root, path):
        if not root:
            return
        if not root.left and not root.right:
            paths.append(path)
            return
        else:
            if root.left  :  dfs(root.left, path+[root.left.val])
            if root.right :  dfs(root.right, path+[root.right.val])
    dfs(root, [root.val])
    print(paths)

binaryTreePaths(root)

def minimumWindowSubstring(S, T):
    s = 0 
    e = 0 
    if S == T:
        return S
    def allElementsPresent(s,t):
        for i in t.keys():
            if i not in s or s[i] < t[i]:
                return False
        return True

    sdict = defaultdict(int)
    tdict = defaultdict(int)

    for i in T:
        tdict[i] += 1 
    minlen = float("inf")
    res = ""
    for e in range(len(S)):
        sdict[S[e]]+=1
        if S[e] in tdict:
            while len(sdict) >= len(tdict) and allElementsPresent(sdict, tdict):
                if (e-s+1)<minlen:
                    res=S[s:e+1]
                    minlen = e-s+1
                sdict[S[s]]-=1
                s+=1
                while s<e and S[s] not in tdict:
                    sdict[S[s]] -= 1
                    s+=1
    return res


# S = "obzcopzocynyrsgsarijyxnkpnukkrvzuwdjldxndmnvevpgmxrmvfwkutwekrffnloyqnntbdohyfqndhzyoykiripdzwiojyoznbtogjyfpouuxvumtewmmnqnkadvzrvouqfbbdiqremqzgevkbhyoznacqwbhtrcjwfkzpdstpjswnpiqxjhywjanhdwavajrhwtwzlrqwmombxcaijzevbtcfsdcuovckoalcseaesmhrrizcjgxkbartdtotpsefsrjmvksqyahpijsrppdqpvmuocofuunonybjivbjviyftsyiicbzxnwnrmvlgkzticetyfcvqcbjvbufdxgcmesdqnowzpshuwcseenwjqhgsdlxatamysrohfnixfprdsljyyfhrnnjsagtuihuczilgvtfcjwgdhpbixlzmakebszxbhrdibpoxiwztshwczamwnninzmqrmpsviydkptjzpktksrortapgpxwojofxeasoyvyprjoguhqobehugwdvtzlenrcttuitsiijswpogicjolfxhiscjggzzissfcnxnvgftxvbfzkukqrtalvktdjsodmtgzqtuyaqvvrbuexgwqzwduixzrpnvegddyyywaquxjxrnuzlmyipuqotkghfkpknqinoidifnfyczzonxydtqroazxhjnrxfbmtlqcsfhshjrxwqvblovaouxwempdrrplefnxmwrwfjtebrfnfanvvmtbzjesctdgbsfnpxlwihalyiafincfcwgdfkvhebphtxukwgjgplrntsuchyjjuqozakiglangxkttsczhnswjksnuqwflmumpexxrznzwxurrysaokwxxqkrggytvsgkyfjrewrcvntomnoazmzycjrjrqemimyhriyxgrzcfuqtjhvjtuhwfzhwpljzajitrhryaqchnuawbxhxrpvyqcvhpggrpplhychyulijhkglinibedauhvdydkqszdbzfkzbvhldstocgydnbfjkcnkfxcyyfbzmmyojgzmasccaahpdnzproaxnexnkamwmkmwslksfpwirexxtymkmojztgmfhydvlqtddewjvsrmyqjrpycbmndhupmdqqabiuelacuvxnhxgtpvrtwfgzpcrbhhtikbcqpctlxszgpfbgcsbaaiapmtsucocmpecgixshrrnhyrpalralbccnxvjzjllarqhznzghswqsnfuyywmzbopyjyauknxddgdthlabjqtwxpxwljvoxkpjjpfvccyikbbrpdsyvlxscuoofkecwtnfkvcnzbxkeabtdusyhrqklhaqreupakxkfzxgawqfwsaboszvlshwzhosojjotgyagygguzntrouhiweuomqptfjjqsxlbylhwtpssdlltgubczxslqjgxuqnmpynnlwjgmebrpokxjnbiltvbebyytnnjlcwyzignmhedwqbfdepqakrelrdfesqrumptwwgifmmbepiktxavhuavlfaqxqhreznbvvlakzeoomykkzftthoemqwliednfsqcnbexbimrvkdhllcesrlhhjsspvfupxwdybablotibypmjutclgjurbmhztboqatrdwsomnxnmocvixxvfiqwmednahdqhxjkvcyhpxxdmzzuyyqdjibvmfkmonfxmohhshpkhmntnoplphqyprveyfsmsxjfosmicdsjrieeytpnbhlsziwxnpmgoxneqbnufhfwrjbqcsdfarybzwaplmxckkgclvwqdbpumsmqkswmjwnkuqbicykoisqwoootrdpdvcuiuswfqmrkctsgrevcxnyncmivsxbpbxzxpwchiwtkroqisnmrbmefbmatmdknaklpgpyqlsccgunaibsloyqpnsibwuowebomrmcegejozypjzjunjmeygozcjqbnrpakdermjcckartbcppmbtkhkmmtcngteigjnxxyzaibtdcwutkvpwezisskfaeljmxyjwykwglqlnofhycwuivdbnpintuyhtyqpwaoelgpbuwiuyeqhbvkqlsfgmeoheexbhnhutxvnvfjwlzfmvpcghiowocdsjcvqrdmkcizxnivbianfpsnzabxqecinhgfyjrjlbikrrgsbgfgyxtzzwwpayapfgueroncpxogouyrdgzdfucfrywtywjeefkvtzxlwmrniselyeodysirqflpduvibfdvedgcrzpzrunpadvawfsmmddqzaaahfxlifobffbyzqqbtlcpquedzjvykvarayfldvmkapjcfzfbmhscdwhciecsbdledspgpdtsteuafzbrjuvmsfrajtulwirzagiqjdiehefmfifocadxfuxrpsemavncdxuoaetjkavqicgndjkkfhbvbhjdcygfwcwyhpirrfjziqonbyxhibelinpllxsjzoiifscwzlyjdmwhnuovvugfhvquuleuzmehggdfubpzolgbhwyeqekzccuypaspozwuhbzbdqdtejuniuuyagackubauvriwneeqfhtwkocuipcelcfrcjcymcuktegiikyosumeioatfcxrheklookaqekljtvtdwhxsteajevpjviqzudnjnqbucnfvkybggaybebljwcstmktgnipdyrxbgewqczzkaxmeazpzbjsntltjwlmuclxirwytvxgvxscztryubtjweehapvxrguzzsatozzjytnamfyiitreyxmanhzeqwgpoikcjlokebksgkaqetverjegqgkicsyqcktmwjwakivtsxjwrgakphqincqrxqhzbcnxljzwturmsaklhnvyungjrxaonjqomdnxpnvihmwzphkyuhwqwdboabepmwgyatyrgtboiypxfavbjtrgwswyvcqhzwibpisydtmltbkydhznbsvxktyfxopwkxzbftzknnwipghuoijrbgqnzovxckvojvsqqraffwowfvqvfcmiicwitrhxdeombgesxexedlakitfovtydxunqnwqqdeeekiwjnwoshqcsljiicgobbbuqakjdonjawgjlezdnqhfdqnmsuavxdpnfzwipmspiabveaarshzwxmirgkmfncvtdrdvfxkpxlkdokxgtwcskmjryyymcthfnkasinihaunohkxaibtsqelockaefjmsuolebtnepauwmrxutspjwaxbmahsjtkfkxlnszribmeofbkyvbjscjtqjakuwvcgunvnonvqbbggfshauqsyznokqbhowjusypfnecffenojfvlblgzntqzlrgzprvhqnpfrrkzxznieiuivajivzijsqijigtatifmbplzqahuidegfoobpymkputzamzvweiyvvzlwihgmmmrcburbgbsdxrfjsbiylitghgcpqjbevvgypxcybubyoijijrhuzcdijfybqbfowlookqmlnplbxvjjosfqviygqyhgamuwzjklbyzopkrnhbywtfoqomweldmlrhjqswctubiknzzvcztyehouvnyiqnvkufaobehxhrjvtisxjlxoumipzjarwvbsaegdkpbsjmpevjbewzuqnfhoohhmdjgfpmjzdmtmykqvtucptwfidpwtwffzolffzqfdearclkyeecuzabjeqhxpmfodsvisnpxrqowdawheydfyhoexvcmihdlzavtqlshdhdgjzpozvvackebhgqppvcrvymljfvooauxcjnbejdivikcoaugxwzsulgfqdtefpehbrlhaoqxwcancuvbqutnfbuygoemditeagmcveatgaikwflozgdhkyfqmjcruyyuemwbqwxyyfiwnvlmbovlmccaoguieu"
# T = "cjgamyzjwxrgwedhsexosmswogckohesskteksqgrjonnrwhywxqkqmywqjlxnfrayykqotkzhxmbwvzstrcjfchvluvbaobymlrcgbbqaprwlsqglsrqvynitklvzmvlamqipryqjpmwhdcsxtkutyfoiqljfhxftnnjgmbpdplnuphuksoestuckgopnlwiyltezuwdmhsgzzajtrpnkkswsglhrjprxlvwftbtdtacvclotdcepuahcootzfkwqhtydwrgqrilwvbpadvpzwybmowluikmsfkvbebrxletigjjlealczoqnnejvowptikumnokysfjyoskvsxztnqhcwsamopfzablnrxokdxktrwqjvqfjimneenqvdxufahsshiemfofwlyiionrybfchuucxtyctixlpfrbngiltgtbwivujcyrwutwnuajcxwtfowuuefpnzqljnitpgkobfkqzkzdkwwpksjgzqvoplbzzjuqqgetlojnblslhpatjlzkbuathcuilqzdwfyhwkwxvpicgkxrxweaqevziriwhjzdqanmkljfatjifgaccefukavvsfrbqshhswtchfjkausgaukeapanswimbznstubmswqadckewemzbwdbogogcysfxhzreafwxxwczigwpuvqtathgkpkijqiqrzwugtr"
# print(minimumWindowSubstring(S, T))

class ListNode(object):
    def __init__(self, val):
        self.val = val 
        self.next = None


def createLinkedList(arr):
    head = None
    for i in arr:
        node = ListNode(i)
        if head == None:
            head=node
        else:
            curr = head
            while curr.next:
                curr=curr.next
            curr.next = node
    return head

def printList(head):
    curr = head
    while curr:
        print(curr.val,end="->")
        curr=curr.next
    
arr = [1,2,2,2,2,3,4,5,6]
head = createLinkedList(arr)
printList(head)
print("\n")

def removeDuplicate(head):
    curr = head
    while curr.next:
        if curr.val == curr.next.val:
            new = curr.next.next
            curr.next = None 
            curr.next = new
        else:
            curr = curr.next
    return head

head = createLinkedList(arr)
printList(removeDuplicate(head))

print("\n")

def maximumSubArray(nums):
    l = len(nums)
    if not l:
        return 0
    res = float("-inf")
    dp = [ [0 for c in range(l)] for r in range(l) ]
    
    dp[0][0] = nums[0] 
    for i in range(1,len(nums)):
        dp[0][i] = nums[i]+dp[0][i-1]
    
    for i in range(1,l):
        for j in range(i,l):
            dp[i][j] = dp[0][j]-dp[0][j-i]
            res = max(res, dp[i][j])
    print(dp)
    return res

print(maximumSubArray([1,2,3,4,5,6]))

# print(maximumSubArray([-2,1,-3,4,-1,2,1,-5,4]))


def mergeInterval(intervals):
    res = []
    intervals = sorted(intervals)
    d = deque()
    for i in intervals:
        d.append(i)

    while len(d)>1:
        node1 = d.popleft()
        node2 = d.popleft()
        if node1[1] < node2[0] or node2[1] < node1[0]:
            d.appendleft(node2)
            res.append(node1)
        else:
            d.appendleft([min(node1[0], node2[0]), max(node1[1], node2[1])])
    
    if len(d):
        res.append(d.pop())
    return (res[::-1])

print(mergeInterval( [[2,3],[4,5],[6,7],[8,9],[1,10]] ))
    
def tohex(num):
    d = {10:'a', 11:'b', 12:'c', 13:'d', 14:'e', 15:'f'}
    ans = ""
    if num == 0:
      return "0"
    if num < 0:
        num = num+2**32
    while num:
        if num%16 >9:
            ans += d[num%16]
        else:
            ans += str(num%16)
        num = num//16
    return ans[::-1]     

print(tohex(26))

import heapq 

# h = []
# heappush(h, (5, 'write code'))
# heappush(h, (7, 'release product'))
# heappush(h, (1, 'write spec'))
# heappush(h, (3, 'create tests'))
# heappop(h)
def kClosest(points, k):

    def distanceFromOrigin(x,y):
        return (x**2)+(y**2)

    h = []
    heapq.heapify(h)
    for i, v in enumerate(points):
        x,y = v
        heapq.heappush(h,(distanceFromOrigin(x,y),i))
    res = []
    for i in range(k):
        res.append(points[heapq.heappop(h)[1]])

    # print(h)
    return res

print(kClosest([[1,3],[-2,2],[5,6],[8,-1],[9,3]], 0))

def findKthLargest(nums, k):

    output = None 
    if k == 0:
        return output
    
    h = []
    heapq.heapify(h)
    for i in nums:
        heapq.heappush(h, i)
    # print(h)

    temp = heapq.nlargest(k, h)
    # print(temp)
    return temp[-1]

print(findKthLargest([3,2,1,5,6,4], k = 2))

def productExceptSelf(nums):
    if len(nums) == 1:
        return nums
    leftproduct = []
    rightproduct = []
    product = 1
    for i in nums:
        leftproduct.append(product)
        product = product*i
    product = 1
    for i in reversed(nums):
        rightproduct.append(product)
        product = product*i

    rightproduct.reverse()
    print(leftproduct, rightproduct)
    final = []
    for i in range(len(leftproduct)):
        final.append(leftproduct[i]*rightproduct[i])
    return final

print(productExceptSelf([1,2,3,4]))


def fractionToDecimal(numerator, denominator):
    n = abs(numerator)  
    d = abs(denominator)
    
    quotient, remainder = divmod(n, d)
    if numerator * denominator < 0:
        sign = "-"
    else:
        sign = ""
    res = [sign+str(quotient)]
    if remainder == 0:
        return "".join(res)
    
    res.append(".")
    t = defaultdict(int)
    while remainder!=0:
        if remainder in t:
            res.insert(t[remainder], "(")
            res.append(")")
            break
        t[remainder] = len(res)
        q, remainder = divmod(remainder*10, d)
        res.append(str(q))

    return "".join(res)
    
a = [1,2,3,4,5,6,7]
a.insert(4,9)
print(a)

def myPowx(n, x):
    k = abs(x)
    product = 1
    while k:
        if k%2 == 1:
            product *= x
        x*=x
        k=k//2

    if x<0:
        return 1/(product)
    else:
        return product


# def subArraySum(nums, k):
#     l = len(nums)
#     dp = [[0 for c in range(l)] for r in range(l)]
#     dp[0][0] = nums[0]
#     count = 0
#     for c in range(1,l):
#         dp[0][c] = nums[c]+dp[0][c-1]
#         if dp[0][c] == k:
#             count+=1
    
#     for r in range(1,l):
#         for c in range(r,l):
#             if r == c:
#                 dp[r][c] = nums[r]
#             else:
#                 dp[r][c] = dp[0][c] - dp[0][r-1]
#             if  dp[r][c] == k:
#                 count += 1
#     print(dp)
#     return count

# nums = [1,2,3,4,5,6]
# k = 6
# print(subArraySum(nums,k))
        
def subArraySum(nums, k):
    l = len(nums)
    d = defaultdict(int)
    d[0] = 1 
    ps = [0]*l
    ps[0] = nums[0]
    d[ps[0]]+=1 
    for i in range(1,l):
        ps[i] = ps[i-1]+nums[i]
        d[ps[i]]+=1
    count = 0 

    for i in ps:
        if i-k in d:
            count+=d[i]
    return(count)

nums = [3,4,7,2,-3,1,4,2]
k = 7
print(subArraySum(nums,k))
         
        
def maxProfit(prices): #Buy once sell once 
    # [7,1,5,3,6,4]
    maxp = 0 
    minv = float("inf")
    for i,v in enumerate(prices):
        if v < minv:
            minv = v
        else:
            maxp = max(maxp, prices[i]-minv)
    return maxp 

print("maxprofit = ", maxProfit([7,1,5,3,6,4]))


prices = [7,6,4,3,1]
def maxProfit2(prices): # buy and sell any number of times
    # its classic dp problem 
    maxProfitSoFar = [0]*len(prices)
    maxProfitSoFar[0] = 0
    for i in range(1,len(prices)):
        if prices[i] < prices[i-1]:
            maxProfitSoFar[i] = maxProfitSoFar[i-1]
        else:
            maxProfitSoFar[i] = prices[i] - prices[i-1]+maxProfitSoFar[i-1]
    
    return maxProfitSoFar[-1]

print("maxprofit2=",maxProfit2(prices))


prices = [3,3,5,0,0,3,1,4] 
def maxProfit3(prices):

    def helper(arr):
        mp = [0]*len(arr)
        maxp = 0
        for i in range(1,len(arr)):
            mp[i] = max(0, mp[i-1]+(arr[i]-arr[i-1]))
            maxp = max(maxp, mp[i])
        return maxp
        
    maxprofit = helper(prices) 
    for i in range(1,len(prices)-1):
        
        profit1 = helper(prices[:i+1])
        print(prices[:i+1], profit1 )
        
        profit2 = helper(prices[i+1:])
        print(prices[i+1:], profit2 )

        tempprofit = profit1 + profit2 
        maxprofit = max( maxprofit, tempprofit)
    return maxprofit

print("maxprofit3 :" , maxProfit3(prices))



# Binary Tree Maximum Path Sum
def sumAtAllLevelNode(root):
    currmax = [float("-inf")]

    def postOrder(root):
        if not root:
            return 0
        left = postOrder(root.left)
        right = postOrder(root.right)
        currmax[0] = max( currmax[0], root.val + left + right )
        return root.val + max(left, right) 
    
    postOrder(root)
    return currmax[0]

def moveZeroes(nums):
    l = 0
    r = l+1
    while l < r:
        while r < len(nums) and nums[r]==0:
            r+=1
        if r >= len(nums):
            break
        if nums[l] == 0 and nums[r]!= 0:
            nums[l], nums[r] = nums[r], nums[l]
        l+=1 
        r=l+1
        
    print(nums)

moveZeroes([0,1,0,3,12])

def isNumber(s):
    s = s.strip()
    exponent = False
    decimal = False 
    sign = False
    for i,v in enumerate(s):
        if (i == 0 or i == len(s)-1) and v in ['e']:
            return False
        if i == len(s)-1 and v in ['+', '-', '.']:
            return False
        if v.isdigit():
            continue
        if v.isalpha() and v != 'e':
            return False
        if v == 'e':
            if exponent:
                return False
            else:
                exponent = True
        if v == '.':
            if decimal or exponent:
                return False
            else:
                decimal = True    
        if v == '+' or v == '-':
            if sign:
                return False
            sign = True
    return True
        
# inputs = ["0", " 0.1 ","abc","1 a","2e10"," -90e3   "," 1e", "e3"," 6e-1", " 99e2.5 ", "53.5e93", " --6 ", "-+3", "95a54e53",".1"]

def firstBadVersion(n):
    l = 0 
    r = n
    while l<r:
        m = (l+r)//2
        if isBadVersion(mid):
            r=m
        else:
            l=m+1
    return l


# def leastInterval(tasks, n):
#     d = defaultdict(int)
#     lastidx = defaultdict(int)
#     for i in tasks:
#         d[i]+=1 

#     currTimer = 0
#     process = []
#     while sum(d.values()):
#         inserted = False
#         for task in d:
#             if d[task] and (task not in lastidx or (currTimer - lastidx[task] > n)):
#                 d[task] -= 1
#                 lastidx[task] = currTimer
#                 process.append(task)
#                 inserted = True
#                 currTimer+=1
#         if not inserted:
#             process.append("idle")
#             currTimer+=1
            
#     print(process)
#     print(len(process))


def leastInterval(tasks, n):
    d = defaultdict(int)
    for i in tasks:
        d[i]+= 1

    lst = sorted(d.values(), reverse=True)
    max_number = lst[0]

    i = 0
    counter = 0 

    while i < len(lst) and lst[i] == max_number:
        counter+=1 
        i+=1

    ret = (max_number-1)*(n+1) + counter
    return max(ret, len(tasks))

print(leastInterval( ["A","A","A","A","A","A","B","C","D","E","F","G"], n = 2))


def searhInRotatedSortedArray():
    res = -1
    if not nums:
        return res
    low, high = 0, len(nums)-1
    while low <= high:
        mid = (low+high)//2
        if nums[mid] == target:
                return mid
        if nums[low] <= nums[mid]:  # left half of whatever the pivot was
            if nums[low] <= target <= nums[mid]: # if left half is sorted i.e. low < mid and target is between that 2
                high = mid-1 
            else:
                low = mid+1
        else:  #go to the right of pivot 
            if nums[mid] <= target <= nums[high]:  # if right half is sorted and target is between that 2 
                low = mid+1 
            else:
                high = mid-1 
    return res


def SearchinRotatedArray2():  # nums could be duplicate
    if not nums:
        return False
    low = 0
    high = len(nums)-1
    while low < high and nums[low] == nums[high]:
        high -= 1
    while low <= high:
        mid = (low+high)//2
        if nums[mid] == target:
            return True
        if nums[low] <= nums[mid]:
            if nums[low] <= target <= nums[mid]:
                high = mid-1
            else:
                low = mid+1
        else:
            if nums[mid] <= target <= nums[high]:
                low = mid+1
            else:
                high = mid-1
    return False