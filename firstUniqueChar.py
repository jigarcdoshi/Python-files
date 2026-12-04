from collections import defaultdict
from collections import Counter

class Solution(object):
    def firstUniqChar(self, s):
        d = defaultdict(int)
        for i, val in enumerate(s):
            if val in d:
                d[val]=-1
            else:
                d[val]=i
        res = float("inf")
        for i in d:
            if d[i] != -1: 
                res = min(res, d[i])

        if res == float("inf"):
            return -1
        else:
            return res


    def frequencySort(self, s):
        c = Counter(s)
        freq_dict = defaultdict(list)
        res = []
        for i,v in c.itens():
            freq_dict[v].append(i)
        freq_dict_sorted = sorted(freq_dict.keys(), reverse=True)
        for i in freq_dict_sorted:
            chars = freq_dict[i]
            for c in chars:
                for _ in xrange(i):
                    res.append(c)

        return "".join(res)

    def checkInclusion(self, s1, s2):
        c1 = Counter(s1)
        for i, v in enumerate(s2):
            if v in s1 and i+len(s1) < len(s2)+1:
                c2 = Counter(s2[i:i+len(s1)])
                if c1==c2:
                    return True
        return False

    def removeDuplicates(self, nums):
        i = 0
        for n in nums:
            s=i-2
            if i < 2 or n > nums[i-2]:
                nums[i] = n
                i += 1
        return i

    # def addSpaces(self, s, d):
    #     print(s)
    #     print(d)

    def replacewords(self, dic, sentence):
        words = sentence.split()
        # print(words)
        res = []
        slen = min([len(i) for i in dic])
        for word in words:
            if len(word) < slen:
                res.append(word)
            else:
                j = 0
                while j < len(word):
                    if word[:j+1] in dic:
                        res.append(word[:j+1])
                        break
                    j+=1
                if j == len(word):
                    res.append(word)
            res.append(" ")
        return ("".join(res)).rstrip()       

    def longestPalindrome(self, s):        
        d = defaultdict(int)
        for i in s: d[i] += 1
        res = sum([v/2*2 for v in d.values()])
        return res + (res < len(s))
            
        c = Counter(s)
        l = 0
        atleastOneOdd = False
        for i in c:
            if c[i] % 2 == 0:
                l=l+c[i]
            else:
                atleastOneOdd = True
                l=(c[i]//2)*2
        if atleastOneOdd:
            return l+1
        else:
            return l    
        

    def fourSumCount(self, A, B, C, D):
        # print(len(A), len(B), len(C), len(D))
        a = defaultdict(int)
        for w in A:
            for x in B:
                a[-w-x]+=1
        ans = 0    
        for y in C:
            for z in D:
                print(y+z)
                ans += a[y+z]
        return ans 

    def islandPerimeter(self, grid):
        rows = len(grid)
        cols = len(grid[0])

        def getPerimeter(i, j):
            s = 0
            if i-1 < 0 or grid[i-1][j] == 0:
                s+=1
            if i+1 >= rows or grid[i+1][j] == 0:
                s+=1
            if j-1 < 0 or grid[i][j-1] == 0:
                s+=1
            if j+1 >= cols or grid[i][j+1] == 0:
                s+=1
            return s 

        perimeter = 0 
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    perimeter +=  getPerimeter(i,j)
        return perimeter

    def maxAreaOfIsland(self, grid):
        rows = len(grid)
        cols = len(grid[0])

        def area(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return 0
            if grid[i][j] == 0:
                return 0
            else:
                grid[i][j] = 0 
                return 1+area(i+1, j) + area(i-1,j) + area(i, j-1)  + area(i, j+1)   

        a = 0
        MAX = -1 
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    a = max(MAX, area(i,j))
                    MAX = a
        return a

    def floodFill(self, image, sr, sc, newColor):
        rows = len(image)
        cols = len(image[0])
        if newColor == image[sr][sc]:
            return image
        def fill(i,j, origcolor):
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return 
            if image[i][j] != origcolor:
                return
            else:
                image[i][j]= newColor
                fill(i+1, j, origcolor)
                fill(i-1, j, origcolor)
                fill(i, j-1, origcolor)
                fill(i, j+1, origcolor)
        fill(sr, sc, image[sr][sc])
        return image

    def findWords(self, words):
        keyboard = {"row1" : "QWERTYUIOP", 
                    "row2" : "ASDFGHJKL", 
                    "row3" : "ZXCVBNM"}
        res = []
        for word in words:
            check = True
            if word[0] in keyboard["row1"]:
                row = keyboard["row1"]
            elif word[0] in keyboard["row2"]:
                row = keyboard["row2"]
            else:
                row = keyboard["row3"]
            for l in word:
                if l.upper() not in row:
                    check = False
                    break
            if check:
                res.append(word)
        return res 

     def makeConnected(self, n, connections):
           


sol = Solution()
# print(sol.firstUniqChar("leetcode"))
# print(sol.frequencySort("tree"))
# print(sol.checkInclusion(s1= "adc", s2 = "dcda"))
# print(sol.removeDuplicates([1,1,1,2,2,2,3,3,4,4,4,4]))
# print(sol.addSpaces("bloombergisfun", ["bloom", "bloomberg", "is" "fun"]))
# print(sol.replacewords(["cat", "bat", "rat"], "the cattle was rattled by the battery"))
# print(sol.longestPalindrome("abccccdd"))
# print(sol.fourSumCount(A = [ 1, 2], B = [-2,-1], C = [-1, 2], D = [ 0, 2]))
# print(sol.maxAreaOfIsland([
#  [0,0,1,0,0,0,0,1,0,0,0,0,0],
#  [0,0,0,0,0,0,0,1,1,1,0,0,0],
#  [0,1,1,0,1,0,0,0,0,0,0,0,0],
#  [0,1,0,0,1,1,0,0,1,0,1,0,0],
#  [0,1,0,0,1,1,0,0,1,1,1,0,0],
#  [0,0,0,0,0,0,0,0,0,0,1,0,0],
#  [0,0,0,0,0,0,0,1,1,1,0,0,0],
#  [0,0,0,0,0,0,0,1,1,0,0,0,0]
#  ]))

# print(sol.floodFill([[0,0,0],[0,1,1]],1,1,1))
print(sol.findWords(["Hello", "Alaska", "Dad", "Peace"]))