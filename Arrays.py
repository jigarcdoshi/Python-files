from collections import defaultdict
from collections import Counter 
from collections import deque
import math

class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.count = 1
        self.left = None 
        self.right = None

class Solution(object):
    def canJump(self, nums):
        lstidx = len(nums)-1
        for i in range(lstidx-1,-1,-1):
            if i+nums[i] >= lstidx:
                lstidx = i
        return not lstidx
        
    def merge(self, intervals):   

        # intervals = sorted(intervals) 
        while len(intervals):
            l = len(intervals)
            for i in range(0,l-1):
                for j in range(i,l):
                    if intervals[i][0] > intervals[j][0]:
                        intervals[i], intervals[j] = intervals[j], intervals[i]
            res = []
         
            while len(intervals)>=2:
                node1 = intervals.pop()
                node2 = intervals.pop()
                if node1[0] > node2[1]:
                    res.append(node1)
                    intervals.append(node2)
                else:
                    temp = []
                    temp.append(min(node1[0], node2[0]))
                    temp.append(max(node1[1], node2[1]))
                    intervals.append(temp)
            if len(intervals):
                res.append(intervals.pop())
            if len(res) == l:
                return res
            intervals = res
    
    def spiralMatrix(self, n):
        h = 1
        matrix = [ [i+j*n for i in range(1,n+1) ] for j in range(0, n) ]
        print(matrix[::-1])

    def uniquePathsWithObstacles(self, obstacleGrid):
        r_max = len(obstacleGrid)-1
        c_max = len(obstacleGrid[0])-1
        if obstacleGrid[r_max][c_max] == 1 or obstacleGrid[0][0] == 1:
            return 0
        memo = {}
        def dfs(r,c):
            if r == r_max and c == c_max:
                return 1
            if r > r_max or c > c_max or obstacleGrid[r][c] == 1:
                return 0
            if (r,c) not in memo:
                memo[r,c] = dfs(r+1, c) + dfs(r, c+1)
            return memo[r,c]            
        return dfs(0,0) 

    def minPathSum(self, grid):
        if not len(grid):
            return 0 
        rows = len(grid)
        cols = len(grid[0])
        summ = [float("inf")]
        # paths = []
        def dfs(r,c, path):
            if r >= rows or c >= cols:
                return 0
            if r == rows-1 and c == cols-1:
                # paths.append(path)
                summ[0] = min(summ[0], sum(path))
                return 0
            if r+1 < rows:
                dfs(r+1, c, path+[grid[r+1][c]])
            if c+1 < cols:
                dfs(r, c+1, path+[grid[r][c+1]])
        
        dfs(0,0,[grid[0][0]])
        # print(paths)
        return summ[0]

    def minPathSum2(self, grid):
        if not len(grid):
            return 0 
        rows = len(grid)
        cols = len(grid[0])
        for i in range(1,cols):
            grid[0][i]+=grid[0][i-1]
        for i in range(1,rows):
            grid[i][0]+=grid[i-1][0]
        for i in range(1,rows):
            for j in range(1,cols):
                grid[i][j]+=min(grid[i-1][j], grid[i][j-1])
        
        return grid[-1][-1]

    def plusOne(self, digits):
        digits = digits[::-1]
        carry = 0
        i = 0
        while i < len(digits):
            if digits[i] != 9:
                digits[i]+=1
                return digits[::-1]
            else:
                while i < len(digits) and digits[i] == 9:
                    digits[i]=0
                    i+=1
                if i == len(digits):
                    digits.append(1)
                    return digits[::-1]

    def addToArrayForm(self, A, K):
        if not K:
            return A
        res = []
        A = A[::-1]
        i = 0
        carry = 0
        while True:
            if K <= 0 and i >= len(A):
                if carry == 1:
                    res.append(1)
                return res[::-1]
            first_digit = second_digit = 0
            if i < len(A):
                first_digit = A[i]
            if K > 0:
                second_digit = K % 10
            temp = first_digit + second_digit + carry
            if temp >= 10:
                carry = 1
                res.append(temp%10)
            else:
                res.append(temp)
                carry = 0
            i+=1
            K = K // 10

    def fallingSquares(self, positions):
        res = []
        if not positions:
            return res
        d = defaultdict(int)
        max_left_pos = -1 
        max_right_pos = float("inf")
        maxheight = 0 

        def isoverlappingbox( l1, r1, lmax, rmax):
            if lmax < l1 < rmax or lmax < r1 < rmax or l1 < lmax < r1 or l1 < rmax < r1:
                return True
            else:
                return False  

        for pos, height in positions:
            curr_left_pos = pos 
            curr_right_pos = pos + height
            if isoverlappingbox(curr_left_pos, curr_right_pos, max_left_pos, max_right_pos):
                maxheight+=height
                i = 0 
                while i < height+1:
                    d[pos+i]= maxheight
                    i+=1
                max_left_pos = curr_left_pos
                max_right_pos = curr_right_pos
            else:
                i = 0
                currmax = -1
                while i < height:
                    currmax = max(currmax, d[pos+i]+height)
                    i+=1
                i = 0
                while i < height:
                    d[pos+i] = currmax
                    i+=1
                if maxheight < currmax:
                    maxheight = currmax
                    max_left_pos = pos
                    max_right_pos = pos+height
            
            res.append(maxheight)
            print(d)
        return res

    def setZeroes(self, matrix):
        if not len(matrix):
            return 
        rows = len(matrix)
        cols = len(matrix[0])
        
        for r in range(rows):
            for c in range(cols):
                if not matrix[r][c]:
                    for i in range(rows):
                        if matrix[i][c]:
                            matrix[i][c] = float("inf")
                    for j in range(cols):
                        if matrix[r][j]:
                            matrix[r][j] = float("inf")
        
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == float("inf"):
                    matrix[r][c] = 0
        print(matrix)

    def searchMatrix(self, matrix, target):
        if not len(matrix):
            return False
        rows = len(matrix)
        cols = len(matrix[0])

        def check(arr):
            l, h = 0, len(arr)-1
            while l <= h:
                mid = l+(h-l)//2
                if target == arr[mid]:
                    return True
                elif target > arr[mid]:
                    l = mid + 1
                else:
                    h = mid - 1 
            return False

        for r in range(rows):
            if matrix[r][0] <= target  and matrix[r][cols-1] >= target:
                if target == matrix[r][0] or target == matrix[r][cols-1]:
                    return True
                if check(matrix[r]):
                    return True
        return False     
    
    def findMin(self, nums):
        if not nums:
            return None
        if nums[0] <= nums[-1]:
            return nums[0]
        low = 0 
        high = len(nums)-1
        while low < high:
            mid = (low+high)//2
            if nums[mid] > nums[mid+1]:
                return nums[mid+1]
            if nums[mid] > nums[high]:
                low = mid+1
            else:
                high = mid

    def findPeakElement(self, nums):
        low = 0 
        high = len(nums)-1
        while low < high:
            mid = low + (high -low)//2
            if nums[mid] < nums[mid+1]:
                low = mid+1
            else:
                high = mid
        return low
         
    def calculateMinumumHP(self, dungeon):
        rows = len(dungeon)
        cols = len(dungeon[0])
        res = []
        visited = [[0 for c in range(cols)] for r in range(rows) ]
        def dfs(r, c, path):
            if r >= rows or  c >= cols:
                return
            # if visited[r][c]:
            #     return 
            # visited[r][c] = 1
            if r == rows-1 and c == cols-1:
                res.append(path)
                return
            if r+1 < rows: 
                dfs(r+1, c, path+[dungeon[r+1][c]])
            if c+1 < cols:
                dfs(r, c+1, path+[dungeon[r][c+1]])

        dfs(0,0,[dungeon[0][0]])
        print(res)

    def insertInterval(self, intervals, newInterval):
        intervals.append(newInterval)
        intervals.sort()
        # print(intervals)
        res = []
        for curr in intervals:
            while res and curr[0] <= res[-1][1]:
                top = res.pop()
                curr = [top[0], max(top[1], curr[1])]
            res.append(curr)
        return res
    
    def fullJustify(self, words, maxWidth):
        out = []
        res = []
        currline = []
        currlinelength = 0
        while words:
            if not currlinelength:
                prependSpace = 0
            else:
                prependSpace = 1
            currword = words.pop(0)
            l = len(currword)
            temp = currlinelength + l + prependSpace
            if  temp > maxWidth:
                print(res)
                out.append(res)
                res = []
                currline = []
                currlinelength = 0
                prependSpace = 0
            currlinelength+=l+prependSpace
            res.append(currword)
        out.append(res)
        print(out)
        for line in out:
            letters = 0
            for word in line:
                letters += len(word)
            gap = len(line) - 1
            requiredSpaces = maxWidth - letters
            print(requiredSpaces)
                         
    def guessHint(self, secret, guess):
        cnt = 0
        common = set(secret) & set(guess)
        for c in common:
            a = secret.count(c)
            b = guess.count(c)
            cnt = cnt+min(a, b)
        guess_right = sum([secret[i] == guess[i] for i in range(len(guess))])

        return str(guess_right)+"A"+str((cnt-guess_right))+"B"

    def countSmaller(self, nums):
        d = defaultdict(list)
        for i,v in enumerate(nums):
            d[v].append(i)
        temp = sorted(d.keys())
        res = []
        for i, v  in enumerate(nums):
            count = 0
            position = i 
            for ele in temp:
                if ele < v:
                    for k in d[ele]:
                        if k > position:
                            count+=1
            res.append(count)
        return res

    def countSmaller2(self, nums):
        if not nums:
            return []
        l = len(nums)-1
        root = TreeNode(nums[l])
        res = [0] 
        for i in range(l-1, -1, -1):
            curr = TreeNode(nums[i])
            connected = False
            cnt = 0
            node = root
            while not connected:
                if curr.val <= node.val:
                    node.count += 1
                    if not node.left:
                        node.left = curr
                        connected = True
                    else:
                        node = node.left
                else:
                    cnt += node.count
                    if not node.right:
                        node.right = curr
                        connected = True
                    else:
                        node = node.right
                                       
            res.append(cnt)
        return res[::-1]

    def subsetsWithDup(self, nums):

        ans = []
        def dfs(combination, depth, j, k):
            if depth == k:
                 if not (sorted(combination) in ans):
                    ans.append(sorted(combination).copy())
                    return 
            else:
                for i in range(j,len(nums)):
                    dfs(combination+[nums[i]], depth+1, i+1, k)

        for i in range(0, len(nums)+1):
            dfs([],0,0,i)

        print(ans)

    def summaryRanges(self, nums):
        res = []
        if not len(nums):
            return res
        l = len(nums)
        s = 0
        while s < l:
            e = s+1
            while e < l and nums[e]-nums[e-1] == 1:
                e+=1
            if s == e-1:
                res.append(str(nums[s]))
            else:
                res.append(str(nums[s])+"->"+str(nums[e-1]))
            s = e
        
        return res
    
    def numDecodings(self, s):

        def helper(s, k):
            if k == 0:
                return 1
            d = len(s)-k
            if s[d] == '0':
                return 0
            if memo[k]:
                return memo[k]
            result = helper(s,k-1)
            if k >= 2 and int(s[d:d+2]) <= 26:
                result += helper(s, k-2)
            memo[k] = result
            return result

        memo = [None]*(len(s)+1)  
        return helper(s, len(s))

    def isPalindrome(self, s):
        s = s.upper()
        def check(i, j):
            if ord(i) >= ord("A") and ord(i) <= ord("Z") and ord(j) >= ord("A") and ord(j) <=ord("Z") and i == j:
                return True
            else:
                return False
        i = 0
        j = len(s)-1
        while i < j:
            if not check(s[i], s[j]):
                return False
            i+=1
            j-=1
        return True

    def shortestCompletingWord(self, licensePlate, words):
        if not words:
            return ""    
        licensePlate = licensePlate.lower()
        res = None
        d = defaultdict(int)
        for i in licensePlate:
            if i.isalpha():
                d[i]+=1
        for word in words:
            s = defaultdict(int)
            for l in word:
                s[l]+=1
            contains = True
            for i in d.keys():
                if i not in s.keys() or d[i] > s[i]:
                    contains = False
            if contains:
                if not res or len(res) > len(word):
                    res = word
        return res

    def largestValsFromLabels(self, values, labels, num_wanted, use_limit):
        dval = defaultdict(list)
        for i, v in enumerate(values):
            dval[v].append(labels[i])
        values.sort(reverse=True)

        dcount = defaultdict(int)
        summ = 0 
        for v in values:
            if len(dval[v]):
                label = dval[v].pop()
            if dcount[label] < use_limit:
                dcount[label]+=1
                summ+=v
                num_wanted-=1
                if not num_wanted:
                    break     
        return summ

    def invalidTransactions(self, transactions):
        d = defaultdict(list)
        invalid = []
        for transaction in transactions:
            listTrans = transaction.split(",")
            d[listTrans[0]].append(listTrans)
            if int(listTrans[2]) > 1000:
                invalid.append(transaction)
            for prevTrans in d[listTrans[0]]:
                if prevTrans[3] != listTrans[3] and abs(int(prevTrans[1]) - int(listTrans[1])) <= 60:
                    if transaction not in invalid:
                        invalid.append(transaction)
                    prevTranstr  = ",".join(prevTrans)
                    if prevTranstr not in invalid:
                        invalid.append(prevTranstr)
                    
        return invalid

    def maxSubArraySum(self, A):
        maxSum = A[0]
        currSum = maxSum
        for i in A:
            currSum = max(i+currSum, i)
            maxSum = max(maxSum, currSum)
        return maxSum    
 
    def minSumSubarray(self, A):
        print(sum(A))
        minSum = float("inf")
        currSum = minSum
        for i in A:
            currSum = min(currSum+i, i)
            minSum = min(minSum, currSum)
        return minSum
    
    def maxSubArraySumCircular(self, A):
        sumArray = sum(A)
        nA = [i for i in A if i<=0]
        if len(nA) == len(A):
            return max(A)
        
        iA = [-i for i in A]
        #implement kadanes Algo to get Maximum in A
        maxSum = A[0]
        currSum = maxSum
        for i in range(1,len(A)):
            currSum = max( currSum+A[i], A[i])
            maxSum = max(maxSum, currSum)
        
        sumArray = sum(iA)
        maxSumIA = iA[0]
        currSum = maxSumIA
        for i in range(1,len(iA)):
            currSum = max( currSum+iA[i], iA[i])
            maxSumIA = max(maxSumIA, currSum)

        maxSumIA = -(sumArray-maxSumIA)
        return max(maxSum, maxSumIA)
        
    def numMatchingSubseq(self, S, words):
        countS = Counter(S)
        res = []
        for word in words:
            countW = Counter(word)
            subset = True
            for i in list(countW):
                if countW[i] > countS[i]:
                    subset = False
            if subset:
                res.append(word)
        return len(res)


    def numMatchingSubseq(self, S, words):
        t = defaultdict(list)
        res = []
        for word in words:
            newS = S
            subset = True
            for letter in word:
                pos = newS.find(letter)
                if pos != -1:
                    newS = newS[pos+1:]
                else:
                    subset = False
            if subset:
                res.append(word)
        return len(res)

    def isSubSequence(self, s, t):
        newS = t
        subset = True
        for letter in s:
            pos = newS.find(letter)
            if pos != -1:
                newS = newS[pos+1:]
            else:
                return False
        if subset:
            return True

    def shiftGrid(self, grid, k):

        rows = len(grid)
        cols = len(grid[0])
        d = deque()
        for r in range(rows):
            for c in range(cols):
                d.append(grid[r][c])
        if k%len(d) == 0:
            return grid
        count = 0
        while count < k:
            d.appendleft(d.pop())
            count+=1
        newgrid = []
        for r in rows:
            temp = []
            for c in cols:
                temp.append(d.popleft)
            newgrid.append(temp)
        
        return newgrid

    def canMakePaliQueries(self, s, queries):
        def isPalindromeWithReplacement(ss, k):
            left = 0 
            right = len(ss)-1
            while left <= right:
                if ss[left] != ss[right]:
                    if k > 0:
                        k-=1
                    else:
                        return False
                else:
                    left+=1
                    right-=1
            return True
        res = []
        for q in queries:
            res.append(isPalindromeWithReplacement(s[q[0]:q[1]+1], q[2]))
        return res

    def zigzag(self, s, numRows):
        matrix = [[0 for i in s] for j in range(numRows)]
        rincr = 1 
        cincr = 0
        r = 0
        c = 0
        for l in s:
            matrix[r][c] = l
            if rincr == 1:
                if r == numRows -1:
                    rincr = -1
                    c+=1
            elif rincr == -1:
                if r == 0:
                    rincr =  1
                if rincr == -1:
                    c+=1
            r = r+rincr
        # print(matrix)
        res = ""
        rows = len(matrix)
        cols = len(matrix[0])
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c]:
                    res+=matrix[r][c]
        return res

    def validMountainArray(self, A):
        if len(A) < 3:
            return False
        countup = 0 
        countdown = 0 
        l = 0
        r = 1
        up = True
        down = False
        while r < len(A):
            if A[r] == A[l]:
                return False
            if up and A[r] > A[l]:
                countup+=1
            elif up and A[r] < A[l]:
                countdown+=1
                down = True
                up = False
            elif down and A[r] >= A[l]:
                return False
            l+=1
            r+=1
        if countup and countdown:
            return True
        else:
            return False
    
    def breakPalindrome(self, palindrome):
        palindrome=list(palindrome)
        n = len(palindrome)
        mid = n//2
        i = 0
        for i in range(mid):
            if palindrome[i]!='a':
                palindrome[i]='a'
                return "".join(palindrome)
        palindrome[-1] = chr(ord(palindrome[-1]) + 1) 
        return "".join(palindrome)

    def balancedString(self, s):
        d = defaultdict(int)
        ls = len(s)
        num = ls//4
        for i in s:
            d[i]+=1
        ss = []
        for j in d.keys():
            count = 0
            if d[j] > num:
                count += d[j]-num
                ss+=[j]*count
        print(ss)
        ss = "".join(ss)

        #Now we need to find minimum window Substring
        l = 0 
        r = 0 
        n = len(ss)
        minlen = len(s)
        css = Counter(ss)
        cs = Counter(s[l:r+1])
        def hasSubstring(s, ss, l, r):
            for i,v in css.items():
                if i not in cs or cs[i] < v:
                    return ""
            return s[l:r+1]
        while l <= ls-n:
            substr = hasSubstring(s, ss,l, r)
            if len(substr) or r == ls-1:
                if len(substr):
                    minlen = min(minlen, len(substr))
                cs[s[l]]-=1                
                l+=1
            else:
                r+=1
                cs[s[r]]+=1
        return minlen 

    def countBinarySubStrings(self, s):
        stack0=[]
        stack1= []
        n = len(s)
        if n<=1:
            return 0
        count = 0 
        i = 0
        while i < len(s):
            while i < n and s[i] == "0":
                if len(stack1):
                    stack1.pop()
                    count+=1
                stack0.append("0")
                i+=1
            stack1=[]
            while i< n and s[i] == "1":
                if len(stack0):
                    stack0.pop()
                    count+=1
                stack1.append("1")
                i+=1
            stack0 = []
        return count

    def maxScore(self, cardPoints, k ):
        n = len(cardPoints)
        total = sum(cardPoints)
        if k == n:
            return total
        else:
            window = n-k
        l = 0
        r = window
        maxScore = float("-inf")
        currSum = sum(cardPoints[:r-1])
        while r < n:
            currSum += cardPoints[r-1]
            maxScore = max(maxScore, total-currSum)
            currSum -= cardPoints[l]
            l+=1
            r+=1
        return maxScore
            
    def longestSubarray(self, nums, limit):
        output = 0
        maxlen = float("-inf") 
        n = len(nums)
        currMax = nums[0]
        currMin = nums[0]
        currMaxidx, currMinIdx = 0, 0
        for i in range(n):
            currMax = nums[i]
            currMin = nums[i]
            for j in range(i,n):
                if nums[j]>=currMax:
                    currMaxIdx = j
                    currMax = nums[j]
                if nums[j]<=currMin:
                    currMinIdx = j
                    currMin = nums[j]
                if abs(currMax - currMin) <= limit:
                    output = max(output, (j-i)+1)
            
        return output

    def maxVowels(self, s, k):
        vowels = ['a','e','i','o','u']
        temp = []
        for i in s:
            if i in vowels:
                temp.append(1)
            else:
                temp.append(0)
        l = 0
        r = k
        res = 0
        if not sum(temp):
            return res
        cursum = sum(temp[l:r-1])
        while r <= len(temp):
            cursum+=temp[r-1]
            res = max(res,cursum)
            cursum-=temp[l]
            l+=1
            r+=1
        return res

    def equalSubString(self, s, t, maxCost ):
        #we create another array that is diff of each position 
        # then we use max window substring with limit K algo 
        temp = []
        for i in range(len(s)):
            ascs = ord(s[i]) - ord('a')
            asct = ord(t[i]) - ord('a')
            temp.append(abs(ascs - asct))
        # print(temp)
        s = 0
        e = 0
        maxlen = 0
        cursum = 0
        for e in range(len(temp)):
            cursum += temp[e]
            if cursum <= maxCost:
                maxlen = max(maxlen, e-s+1)
            else:
                cursum-=temp[s]
                s+=1
        return maxlen

    def characterReplacement(self, s, k):
        n = len(s)
        charCount = [0]*26 
        res = float("-inf")
        left = 0
        right = 0 
        maxCount = 0
        maxlen = 0
        for right in range(n):
            charCount[ord(s[right])-ord("A")]+=1
            currCharCount = charCount[ord(s[right])-ord("A")]
            maxCount = max(maxCount, currCharCount)
            window = right-left+1
            while (window - maxCount) > k:
                charCount[ord(s[left])-ord("A")]-=1
                left+=1
            maxlen = max(maxlen, window)
        return maxlen

    def maxConsecutiveOnes(self, nums):
        previousOne = False
        count = 0
        res = 0
        for i in nums:
            if not i:
                previousOne = False
                continue
            else:
                if not previousOne:
                    count=1
                else:
                    count+=1
                previousOne = True
            res = max(res,count)
        return res

    def findMaxConecutiveOnes(self, nums):
        n = len(nums)
        left = 0
        right = 0 
        maxlen = 0
        zeroPointer = None
        for right, val  in enumerate(nums):
            if val == 0:
                if zeroPointer is not None:
                    left = zeroPointer+1 
                zeroPointer = right
            maxlen = max(maxlen, right-left+1)           
        return maxlen 
            
    def longestOnes(self, A, K):
        n = len(A)
        left = 0 
        maxlen = 0
        currSum = 0  
        for right, val in enumerate(A):
            currSum += A[right]
            while(right-left+1 - currSum > K):
                currSum-=A[left]
                left+=1 
            maxlen = max(maxlen, right-left+1 )

        return maxlen

    def circularArrayLoop(self, nums):
        n = len(nums)
        output = False 
        for i, v in enumerate(nums):
            visited = [0]*n
            check = True
            j=i
            if v > 0:
                direction = 1
            else:
                direction = -1
            loop = 0
            while nums[j] and check: 
                visited[j] = 1
                if direction == 1 and nums[j] < 0:
                    check = False
                    break
                if direction == -1 and nums[j] > 0:
                    check = False
                    break
                nextidx = j+nums[j]
                
                if direction == 1 and nextidx >= n:
                    nextidx %= n
                    loop = 1
                if direction == -1 and nextidx < 0:
                    nextidx = n+nextidx
                j=nextidx
                if loop and visited[j] and sum(visited) > 1:
                    return True
                elif loop and visited[j] and sum(visited) <= 1:
                    return False
                if loop and j > i:
                    check = False
        
        output = False
        return output

    def checkValidString(self, s):
        if not len(s):
            return True
        brackets = []
        stars = []

        for i, v in enumerate(s):
            if v == "(":
                brackets.append(i)
            if v == "*":
                stars.append(i)
            elif v == ")":
                if len(brackets):
                    brackets.pop()
                elif len(stars):
                    stars.pop()
                else:
                    return False
        
        while len(brackets):
            if not len(stars) and len(brackets):
                return False 
            if brackets.pop() > stars.pop():
                return False
        return True

    def maxAreaCake(self, h, w, horizonalCuts, verticalCuts):
        hc = [0] + horizontalCuts + [h]
        vc = [0] + verticalCuts + [w]
        
        hc.sort()
        vc.sort()
        
        maxH = 0
        maxV = 0
        for i in range(1,len(hc)):
            maxH = max(maxH, hc[i]- hc[i-1])
        
        for i in range(1,len(vc)):
            maxV = max(maxV, vc[i]- vc[i-1])
        
        return (maxH * maxV) % (10**9 + 7)

    def sumSubarrayMins(self, A):
        n = len(A)
        previousSmaller = [0]*n
        nextSmaller = [-1]*n
        stack = [0]
        #code for getting Gap of current index and previous smaller element
        for i in range(1,n):
            if A[i] > A[stack[-1]]:
                previousSmaller[i] = 1
            else:
                while len(stack) and A[stack[-1]] > A[i]:
                    stack.pop()
                if len(stack): 
                    previousSmaller[i] = i-stack[-1]
                else:
                    previousSmaller[i] = i+1
            stack.append(i)
        print(previousSmaller)
        # code for getting gap of current index and next smaller element 
        stack = []
        for i in range(n):
            if not len(stack) or A[i] > A[stack[-1]]:
                stack.append(i)
            else:
                while len(stack) and A[stack[-1]] > A[i]:
                    temp = stack.pop()
                    nextSmaller[temp] = (i - temp)
                stack.append(i)

        for i,v in enumerate(nextSmaller):
            if v == -1:
                nextSmaller[i] = n-i-1

        print(nextSmaller)

        summ = 0 
        for i,v in enumerate(A):
            summ += v*(previousSmaller[i])*(nextSmaller[i]+1)
            summ = summ % 1000000007

        return summ

    #Monotone Stacks 
    def previousSmaller(self, A):
        stack = []
        left = [0] * len(A)
        for i in range(len(A)):                      # Loop forward 
            while(stack and stack[-1] >= A[i]):      # increasing Stack 
                stack.pop()
            if len(stack):
                left[i] = stack[-1]
            else: 
                left[i] = -1
            stack.append(A[i])
        return left

    def nextSmaller(self, A):
        stack = []
        left = [0] * len(A)
        for i in range(len(A)-1,-1, -1):          #Loop backward 
            while(stack and stack[-1] > A[i]):    # Increasing stack
                stack.pop()
            if len(stack):
                left[i] = stack[-1]
            else: 
                left[i] = -1
            stack.append(A[i])
        return left

    def previousGreater(self, A):
        stack = []
        left = [0] * len(A)
        for i in range(len(A)):                  # Loop forward 
            while(stack and stack[-1] < A[i]):   # Decreasing stack 
                stack.pop()
            if len(stack):
                left[i] = stack[-1]
            else: 
                left[i] = -1
            stack.append(A[i])
        return left

    def nextGreater(self, A):
        stack = []
        left = [0] * len(A)
        for i in range(len(A)-1,-1, -1):              # Loop backwards 
            while(stack and stack[-1] < A[i]):        # Decreasing stack 
                stack.pop()
            if len(stack):
                left[i] = stack[-1]
            else: 
                left[i] = -1
            stack.append(A[i])
        return left

    def exist(self, board, word):
        rows = len(board)
        if rows:
            cols = len(board[0])
        def explore_neighbors(r, c, rows, cols, visited, idx):
            dr = [1, -1, 0, 0]
            dc = [0, 0, -1, 1]
            d = ["down", "up", "left", "right"]
            if idx == len(word):
                return True
            for i in range(4):
                rr = r+dr[i]
                cc = c+dc[i]
                print(f"checking {d[i]} neighbors of ", board[r][c])
                if rr < 0 or cc < 0:
                    continue
                if rr >= rows or cc >= cols:
                    continue 
                if visited[rr][cc] or board[rr][cc] != word[idx]:
                    continue
                if board[rr][cc] == word[idx]:
                    print("found ==> ", board[rr][cc])
                    visited[rr][cc] = 1
                    if explore_neighbors(rr, cc, rows, cols, visited, idx+1):
                        return True
                    else:
                        visited[rr][cc] = 0

        for r in range(rows):
            for c in range(cols):
                print(board[r][c], word[0])
                if board[r][c] == word[0]:
                    visited = [[0 for _ in range(cols)] for _ in range(rows)]
                    visited[r][c] = 1
                    if explore_neighbors(r, c, rows, cols, visited, 1):
                        return True

        return False

    def maxDiff(self, num):
        s = list(str(num))
        tempidx = None
        temp = None

        for i in range(len(s)):
            if i == 0:
                if s[i] != '1':
                    temp = s[i]
                    s[i] = '1'
                    tempidx = 0
                    break
            elif s[i]!='0' and s[i]!=s[0]:
                temp = s[i]
                tempidx = i
                break
        if temp:
            for i in range(1,len(s)):
                if s[i] == temp:
                    if tempidx:
                        s[i]='0'
                    else:
                        s[i]='1'

        minnum = "".join(s)
        # print(minnum)
        temp = None 
        s = list(str(num))
        for i in range(len(s)):
            if s[i] != '9':
                temp = s[i]
                break
        if temp:
            for i in range(len(s)):
                if s[i] == temp:
                    s[i] = '9'
        maxnum = "".join(s)
        # print(maxnum)
        return int(maxnum) - int(minnum)

    def isToeplitzMatrix(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])
    
        for c in range(cols):
            temp = matrix[0][c]
            # print(temp)
            j=1
            for r in range(1, rows):
                if c+j < cols :
                    if matrix[r][c+j] != temp:
                        return False
                j+=1         
        for r in range(rows):
            temp = matrix[r][0]
            # print(temp)
            j=1
            for c in range(1, cols):
                if r+j < rows :
                    if matrix[r+j][c] != temp:
                        return False
                j+=1         
        return True    

    def lengthOfLIS(self, nums): #Longest Increasing Subsequence
        l = len(nums)
        if not l:
            return 0 
        if l == 1:
            return 1 
        T = [1]*l
        for i in range(1,l):
            for j in range(0,i):
                if nums[j] < nums[i]:
                    T[i] = max(T[i], T[j]+1)
        
        # print(T)
        maxlen = 0
        for i in range(l):
            maxlen = max(maxlen, T[i])
        return maxlen

    def lenOfLIS(self, nums):
        l = len(nums)
        def LISHelper(nums, prevVal, currIdx, l):
            if currIdx == l:
                return 0
            taken = 0 
            nottaken = 0 
            if nums[currIdx] > prevVal:
                taken = 1+LISHelper(nums, nums[currIdx], currIdx+1, l)
            nottaken = LISHelper(nums, prevVal, currIdx+1, l)
            return max(taken, nottaken)    

        print(LISHelper(nums, float("-inf"), 0, l))
        
    def numMagicSquaresInside(self, grid):
        rows = len(grid)
        cols = len(grid[0])
        def checkGridSum(i, j, rows, cols):
            if i+3 > rows or j+3 > cols:
                return False
            if sorted(set(grid[i+k][j+e] for k in range(3) for e in range(3))) != [1,2,3,4,5,6,7,8,9]:
                return False
            temp = sum(grid[i][j:j+3])
            for r in range(i,i+3):
                if sum(grid[r][j:j+3]) != temp:
                    return False

            for c in range(j, j+3):
                sumcol = 0
                for r in range(i,i+3):
                    sumcol += grid[r][c]
                if sumcol != temp:
                    return False
            sumdiag = 0
            for r in range(3):
                sumdiag += grid[i+r][j+r]
            if sumdiag != temp:
                return False
            sumdiag = 0
            for r in range(3):
                sumdiag += grid[i+r][j+(2-r)]
            if sumdiag != temp:
                return False
            
            return True

        count = 0
        for r in range(rows):
            for c in range(cols):
                if checkGridSum(r, c, rows, cols):
                    count+=1

        return count


    def countNegatives(self, grid):
        return sum([a < 0 for r in grid for a in r])


    def gameOfLife(self, board):
        A = board
        rows = len(A)
        cols = len(A[0])
        B = [[0 for c in range(cols)]for r in range(rows)]

        def liveNeighbors(r, c, rows, cols):
            dr = [1, -1, 0, 0, 1, 1, -1, -1]
            dc = [0, 0, 1, -1, 1, -1, -1, 1]
            count = 0
            for i in range(8):
                rr = r+dr[i]
                cc = c+dc[i]
                if rr < 0 or cc < 0:
                    continue 
                if rr >= rows or cc >= cols:
                    continue
                if A[rr][cc]:
                    count+=1 
            return count

        for r in range(rows):
            for c in range(cols):
                ln = liveNeighbors(r, c, rows, cols)
                if A[r][c] == 1 and (ln < 2 or ln > 3 ):
                    B[r][c] = 0
                elif A[r][c] == 1 and (ln == 2 or ln ==3) or (A[r][c] == 0 and ln == 3 ):
                    B[r][c] = 1
        board = B
        return board

                    
        


sol = Solution()
grid = [
  [0,1,0],
  [0,0,1],
  [1,1,1],
  [0,0,0]
]
print(sol.gameOfLife(grid))
# print(sol.lengthOfLIS([1,3,6,7,9,4,10,5,6]))
# sol.lenOfLIS([9,4])
# matrix= [  [1,2,3,4],
#             [5,1,2,3],
#             [9,5,1,2]
#         ]
# print(sol.isToeplitzMatrix(matrix))

# nums = [111]
# for i in nums:
#     print(sol.maxDiff(i))
# nums = [6,2,9,4,3,1,5]

# board =[["A","B","C","E"],
#         ["S","F","E","S"],
#         ["A","D","E","E"]]
# words= ["ABCESEEEFS"]

# board = [["a","b"],["c","d"]]
# words = ["cdba"]
# for i in words:
#     print(sol.exist(board, i))
# sol.previousSmallerElement(nums)
# sol.previousLargerElement(nums)
# sol.nextGreaterElement(nums)
# sol.nextSmallerElement(nums)

# print(sol.sumSubarrayMins(nums))
# print(sol.previousSmaller(nums))
# print(sol.nextSmaller(nums))
# print(sol.previousGreater(nums))
# print(sol.nextGreater(nums))


# print(sol.checkValidString("()"))
# print(sol.checkValidString("(*)"))
# print(sol.checkValidString("(*))"))
# print(sol.checkValidString("((*"))


# print(sol.findMaxConecutiveOnes([1,0,1,1,0,1]))
# print(sol.longestOnes([1,1,1,0,0,0,1,1,1,1,0], K = 2))
# print(sol.longestOnes([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], K = 3))
# print(sol.circularArrayLoop([-1,2]))
# print(sol.equalSubString(s = "abcd", t = "acde", maxCost = 0))
# print(sol.characterReplacement("ABAB", k = 2))
# print(sol.maxConsecutiveOnes([1,1,0,1,1,1]))
# sol.countBinarySubStrings("00110011")
# sol.countBinarySubStrings("10101")

# print(sol.maxScore([1,2,3,4,5,6,1], 3))
# print(sol.longestSubarray([4,2,2,2,4,4,2,2], 0))
# print(sol.maxVowels(s = "abciiidef", k = 3))
# print(sol.maxVowels(s = "aeiou", k = 2))
# print(sol.maxVowels(s = "rhythms", k = 3))
# print(sol.maxVowels(s = "tryhard", k = 4))

# print( sol.canMakePaliQueries(s = "abcda", queries = [[3,3,0],[1,2,0],[0,3,1],[0,3,2],[0,4,1]]))
# print(sol.zigzag("PAYPALISHIRING",4))
# print(sol.validMountainArray([1,3,2]))
# print(sol.breakPalindrome("abccba"))
# print(sol.breakPalindrome("aa"))
# print(sol.breakPalindrome("a"))

# print(sol.balancedString('WQWRQQQW'))


# print(sol.invalidTransactions(transactions = 
#     [  "xnova,261,1949,chicago",
#         "chalicefy,709,1171,amsterdam"
#     ]))
# print(sol.maxSubArraySum([5,-3,5]))
# print(sol.minSumSubarray([2,1,3,4,1,2,1,5,4]))
# print(sol.maxSubArraySumCircular([-5,-3,-7,0]))
# print(sol.numMatchingSubseq(S = "ricogwqznwxxcpueelcobbbkuvxxrvgyehsudccpsnuxpcqobtvwkuvsubiidjtccoqvuahijyefbpqhbejuisksutsowhufsygtwteiqyligsnbqglqblhpdzzeurtdohdcbjvzgjwylmmoiundjscnlhbrhookmioxqighkxfugpeekgtdofwzemelpyjsdeeppapjoliqlhbrbghqjezzaxuwyrbczodtrhsvnaxhcjiyiphbglyolnswlvtlbmkrsurrcsgdzutwgjofowhryrubnxkahocqjzwwagqidjhwbunvlchojtbvnzdzqpvrazfcxtvhkruvuturdicnucvndigovkzrqiyastqpmfmuouycodvsyjajekhvyjyrydhxkdhffyytldcdlxqbaszbuxsacqwqnhrewhagldzhryzdmmrwnxhaqfezeeabuacyswollycgiowuuudrgzmwnxaezuqlsfvchjfloczlwbefksxsbanrektvibbwxnokzkhndmdhweyeycamjeplecewpnpbshhidnzwopdjuwbecarkgapyjfgmanuavzrxricbgagblomyseyvoeurekqjyljosvbneofjzxtaizjypbcxnbfeibrfjwyjqrisuybfxpvqywqjdlyznmojdhbeomyjqptltpugzceyzenflfnhrptuugyfsghluythksqhmxlmggtcbdddeoincygycdpehteiugqbptyqbvokpwovbnplshnzafunqglnpjvwddvdlmjjyzmwwxzjckmaptilrbfpjxiarmwalhbdjiwbaknvcqovwcqiekzfskpbhgxpyomekqvzpqyirelpadooxjhsyxjkfqavbaoqqvvknqryhotjritrkvdveyapjfsfzenfpuazdrfdofhudqbfnzxnvpluwicurrtshyvevkriudayyysepzqfgqwhgobwyhxltligahroyshfndydvffd", 
#                             words = ["iowuuudrgzmw","azfcxtvhkruvuturdicnucvndigovkzrq","ylmmo","maptilrbfpjxiarmwalhbd","oqvuahijyefbpqhbejuisksutsowhufsygtwteiqyligsnbqgl","ytldcdlxqbaszbuxsacqwqnhrewhagldzhr","zeeab","cqie","pvrazfcxtvhkruvuturdicnucvndigovkzrqiya","zxnvpluwicurrtshyvevkriudayyysepzq","wyhxltligahroyshfn","nhrewhagldzhryzdmmrwn","yqbvokpwovbnplshnzafunqglnpjvwddvdlmjjyzmw","nhrptuugyfsghluythksqhmxlmggtcbdd","yligsnbqglqblhpdzzeurtdohdcbjvzgjwylmmoiundjsc","zdrfdofhudqbfnzxnvpluwicurrtshyvevkriudayyysepzq","ncygycdpehteiugqbptyqbvokpwovbnplshnzafun","gdzutwgjofowhryrubnxkahocqjzww","eppapjoliqlhbrbgh","qwhgobwyhxltligahroys","dzutwgjofowhryrubnxkah","rydhxkdhffyytldcdlxqbaszbuxs","tyqbvokpwovbnplshnzafunqglnpjvwddvdlmjjyzmwwxzjc","khvyjyrydhxkdhffyytldcdlxqbasz","jajekhvyjyrydhxkdhffyytldcdlxqbaszbuxsacqwqn","ppapjoliqlhbrbghq","zmwwxzjckmaptilrbfpjxiarm","nxkahocqjzwwagqidjhwbunvlchoj","ybfxpvqywqjdlyznmojdhbeomyjqptltp","udrgzmwnxae","nqglnpjvwddvdlmjjyzmww","swlvtlbmkrsurrcsgdzutwgjofowhryrubn","hudqbfnzxnvpluwicurr","xaezuqlsfvchjf","tvibbwxnokzkhndmdhweyeycamjeplec","olnswlvtlbmkrsurrcsgdzu","qiyastqpmfmuouycodvsyjajekhvyjyrydhxkdhffyyt","eiqyligsnbqglqblhpdzzeurtdohdcbjvzgjwyl","cgiowuuudrgzmwnxaezuqlsfvchjflocz","rxric","cygycdpehteiugqbptyqbvokpwovbnplshnzaf","g","surrcsgd","yzenflfnhrptuugyfsghluythksqh","gdzutwgjofowhryrubnxkahocqjzwwagqid","ddeoincygycdpeh","yznmojdhbeomyjqptltpugzceyzenflfnhrptuug","ejuisks","teiqyligsnbqglqblhpdzzeurtdohdcbjvzgjwylmmoi","mrwnxhaqfezeeabuacyswollycgio","qfskkpfakjretogrokmxemjjbvgmmqrfdxlkfvycwalbdeumav","wjgjhlrpvhqozvvkifhftnfqcfjmmzhtxsoqbeduqmnpvimagq","ibxhtobuolmllbasaxlanjgalgmbjuxmqpadllryaobcucdeqc","ydlddogzvzttizzzjohfsenatvbpngarutztgdqczkzoenbxzv","rmsakibpprdrttycxglfgtjlifznnnlkgjqseguijfctrcahbb","pqquuarnoybphojyoyizhuyjfgwdlzcmkdbdqzatgmabhnpuyh","akposmzwykwrenlcrqwrrvsfqxzohrramdajwzlseguupjfzvd","vyldyqpvmnoemzeyxslcoysqfpvvotenkmehqvopynllvwhxzr","ysyskgrbolixwmffygycvgewxqnxvjsfefpmxrtsqsvpowoctw","oqjgumitldivceezxgoiwjgozfqcnkergctffspdxdbnmvjago","bpfgqhlkvevfazcmpdqakonkudniuobhqzypqlyocjdngltywn","ttucplgotbiceepzfxdebvluioeeitzmesmoxliuwqsftfmvlg","xhkklcwblyjmdyhfscmeffmmerxdioseybombzxjatkkltrvzq","qkvvbrgbzzfhzizulssaxupyqwniqradvkjivedckjrinrlxgi","itjudnlqncbspswkbcwldkwujlshwsgziontsobirsvskmjbrq","nmfgxfeqgqefxqivxtdrxeelsucufkhivijmzgioxioosmdpwx","ihygxkykuczvyokuveuchermxceexajilpkcxjjnwmdbwnxccl","etvcfbmadfxlprevjjnojxwonnnwjnamgrfwohgyhievupsdqd","ngskodiaxeswtqvjaqyulpedaqcchcuktfjlzyvddfeblnczmh","vnmntdvhaxqltluzwwwwrbpqwahebgtmhivtkadczpzabgcjzx","yjqqdvoxxxjbrccoaqqspqlsnxcnderaewsaqpkigtiqoqopth","wdytqvztzbdzffllbxexxughdvetajclynypnzaokqizfxqrjl","yvvwkphuzosvvntckxkmvuflrubigexkivyzzaimkxvqitpixo","lkdgtxmbgsenzmrlccmsunaezbausnsszryztfhjtezssttmsr","idyybesughzyzfdiibylnkkdeatqjjqqjbertrcactapbcarzb","ujiajnirancrfdvrfardygbcnzkqsvujkhcegdfibtcuxzbpds","jjtkmalhmrknaasskjnixzwjgvusbozslrribgazdhaylaxobj","nizuzttgartfxiwcsqchizlxvvnebqdtkmghtcyzjmgyzszwgi","egtvislckyltpfogtvfbtxbsssuwvjcduxjnjuvnqyiykvmrxl","ozvzwalcvaobxbicbwjrububyxlmfcokdxcrkvuehbnokkzala","azhukctuheiwghkalboxfnuofwopsrutamthzyzlzkrlsefwcz","yhvjjzsxlescylsnvmcxzcrrzgfhbsdsvdfcykwifzjcjjbmmu","tspdebnuhrgnmhhuplbzvpkkhfpeilbwkkbgfjiuwrdmkftphk","jvnbeqzaxecwxspuxhrngmvnkvulmgobvsnqyxdplrnnwfhfqq","bcbkgwpfmmqwmzjgmflichzhrjdjxbcescfijfztpxpxvbzjch","bdrkibtxygyicjcfnzigghdekmgoybvfwshxqnjlctcdkiunob","koctqrqvfftflwsvssnokdotgtxalgegscyeotcrvyywmzescq","boigqjvosgxpsnklxdjaxtrhqlyvanuvnpldmoknmzugnubfoa","jjtxbxyazxldpnbxzgslgguvgyevyliywihuqottxuyowrwfar","zqsacrwcysmkfbpzxoaszgqqsvqglnblmxhxtjqmnectaxntvb","izcakfitdhgujdborjuhtwubqcoppsgkqtqoqyswjfldsbfcct","rroiqffqzenlerchkvmjsbmoybisjafcdzgeppyhojoggdlpzq","xwjqfobmmqomhczwufwlesolvmbtvpdxejzslxrvnijhvevxmc","ccrubahioyaxuwzloyhqyluwoknxnydbedenrccljoydfxwaxy","jjoeiuncnvixvhhynaxbkmlurwxcpukredieqlilgkupminjaj","pdbsbjnrqzrbmewmdkqqhcpzielskcazuliiatmvhcaksrusae","nizbnxpqbzsihakkadsbtgxovyuebgtzvrvbowxllkzevktkuu","hklskdbopqjwdrefpgoxaoxzevpdaiubejuaxxbrhzbamdznrr","uccnuegvmkqtagudujuildlwefbyoywypakjrhiibrxdmsspjl","awinuyoppufjxgqvcddleqdhbkmolxqyvsqprnwcoehpturicf"]))

# sol.subsetsWithDup([1,2,2])
# print(sol.summaryRanges([0,1,2,4,5,7]))
# print(sol.summaryRanges([0,2,3,4,6,8,9]))
# print( sol.numDecodings("1124"))
# print(sol.isPalindrome("PP"))
# print(sol.largestValsFromLabels([3,2,3,2,1], [1,0,2,2,1], 2, 1))


# print(sol.shortestCompletingWord(licensePlate = "1s3 456", words = ["looks", "pest", "stew", "show"]))
# print(sol.shortestCompletingWord(licensePlate = "1s3 PSt", words = ["step", "steps", "stripe", "stepple"]))
# print(sol.insertInterval(intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]))
# sol.fullJustify(words = ["This", "is", "an", "example", "of", "text", "justification."] , maxWidth = 16)
# print(sol.guessHint("1807", "7810"))
# print(sol.countSmaller2(arr))
# sol.fullJustify(["Science", "is", "what", "we", "understand", "well", "enough", "to", "explain","to", "a", "computer.", "Art", "is", "everything", "else", "we", "do"], 20)
# dungeon = [[-2, -3,  3],
#            [-5, -10, 1],
#            [10,  30, -5] 
#           ]
# print(sol.calculateMinumumHP(dungeon))
# A = [2,1,2,4,2,2]
# B = [5,2,6,2,3,2]
# sol.minDominoRotations(A, B)
# print(sol.findMin([1]))
# print(sol.plusOne([9,9,9,9]))
# print(sol.canJump([3,2,1,0,4]))
# print(sol.merge([[2,3],[4,5],[6,7],[8,9],[1,10]]))
# print(sol.merge([[1,3],[2,6],[8,10],[15,18]]))
# sol.spiralMatrix(3)
# matrix = [[0,0,0],
#           [0,1,0],
#           [0,0,0]]
# print(sol.uniquePathsWithObstacles(matrix))
# grid = [
#   [1,3,1],
#   [1,5,1],
#   [4,2,1]
# ]
# print(sol.minPathSum2(grid))
# print(sol.addToArrayForm([0], K = 23))
# print(sol.fallingSquares([[9,6],[2,2],[2,6]]))
# matrix = [
#   [0,1,2,0],
#   [3,4,5,2],
#   [1,3,1,5]
# ]
# # sol.setZeroes(matrix)
# matrix = [  
#     [1,   4,  7, 11, 15],
#     [2,   5,  8, 12, 19],
#     [3,   6,  9, 16, 22],
#     [10, 13, 14, 17, 24],
#     [18, 21, 23, 26, 30]
# ]
# target = 5
# print(sol.searchMatrix(matrix, target))
# target = 20
# print(sol.searchMatrix(matrix, target))
