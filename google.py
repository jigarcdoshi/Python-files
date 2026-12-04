from collections import defaultdict, deque
from email.policy import default
from functools import lru_cache
from bisect import bisect_left, bisect_right
from os import stat
from re import search
from turtle import distance

from TwoSigma import A

s = "aa"
p = "a"
def wildCharMatching(s:str, p:str) -> bool: 
        def remove_duplicate_stars(p: str) -> str:
            new_string = []
            for char in p:
                if not new_string or char != '*':
                    new_string.append(char)
                elif new_string[-1] != '*':
                    new_string.append(char)
            return ''.join(new_string)
        
        @lru_cache
        def f(i:int, j:int)->bool:
            
            if (i,j) in dp:
                return dp[(i,j)]

            if i < 0 and j < 0:
                return True
            elif i < 0 and j >= 0:
                while j >= 0 and p[j] == "*":
                    j=j-1
                return j < 0
            elif j < 0 and i >= 0:
                dp[(i,j)] =  False
            elif i == 0 and j == 0:
                return s[i] == p[j] or p[j] == "?" or p[j] == "*"
            # If pattern has same character or its a '?' we move both 
            # pointers and check the rest of the string
            elif s[i] == p[j] or p[j] == "?": 
                dp[(i,j)] = f(i-1, j-1)
            elif p[j] == "*":  # if pattern is an "*", we either move ahead the pattern pointer or stay at same location 
                dp[(i,j)] =  f(i-1, j-1) or f(i-1, j) or f(i, j-1)
            else:
                dp[(i,j)]  = False # if pattern pointer is neither a '?' or a '*'and doesnt even match the string its a False 
            return dp[(i,j)]
        
        p = remove_duplicate_stars(p)
        # print(p)
        dp = {}
        return f(len(s)-1, len(p)-1 )  

# print( wildCharMatching(s, p) )


def regExMatching(s, p): 
    def f(i, j):
        if (i,j) in dp:
            return dp[(i,j)]
        if i < 0 and j < 0:
            return True
        elif j < 0 and i >= 0: 
            return False
        elif i < 0 and j >= 0:
            if p[j] == "*":
                dp[(i,j)] = f(i,j-2)
            else:
                dp[(i,j)] = False
        elif s[i] == p[j] or p[j] == ".": 
            dp[(i,j)] = f(i-1, j-1)
        elif p[j] == "*":
            left = False 
            right = False
            left = f(i,j-2)
            if s[i] == p[j-1] or p[j-1] == ".":
                right = f(i-1, j)
            dp[(i,j)] = left or right
        else:
            dp[(i,j)] = False
        return dp[(i,j)]

    dp = {}
    
    return f(len(s)-1, len(p)-1)


s = "aaa"
p = "ab*a*c*a"

s = "aasdfasdfasdfasdfas"
p = "aasdf.*asdf.*asdf.*asdf.*s"


# s = "mi ss i ss i pp i"
# p = "mi s* i s*   p* ."

s = "aab"
p = "c*a*b"
print( regExMatching(s,p) )


def permutations(arr):
    if len(arr) == 0: 
        return []
    if len(arr) == 1:
        return [arr]
    l = [] 
    for i in range(len(arr)):
        m = arr[i]
        remlst = arr[:i] + arr[i+1:]
        for p in permutations(remlst):
            l.append([m] + p)
    return l 

for p in permutations([1,2,3]):
    print(p)




s = "wordgoodgoodgoodbestword"
words = ["word","good","best","word"]

s = "barfoothefoobarman"
words = ["foo","bar"]


def subStringWithAllConcatenation(s, words): 
    
    #create all permutation of words
    # for e.g. if we have "foo", "bar" "cat" then 
    # "foobarcat" "foocatbar" "catfoobar" "catbarfoo" "barfoocat" "barcatfoo"
    d = defaultdict(int)
    for word in words: 
        d[word]+=1
    l = len(words)*len(words[0])

    result = []
    def compare(d1, d2):
        for word in d1:
            if word not in d2 or d1[word]!=d2[word]:
                return False
        return True
    
    for i in range(len(s)-l+1):
        extract_word = s[i:i+l]
        print(extract_word)
        k = 0
        another_dict = defaultdict(int)
        for _ in range(len(words)):
            another_dict[extract_word[k:k+len(words[0])]]+=1 
            k+=len(words[0])
        print(another_dict)
        if compare(another_dict, d):
            result.append(i)
    
    return result

print(subStringWithAllConcatenation(s, words))


grid = [ [3, 0, 1, 4, 2], 
         [5, 6, 3, 2, 1],
         [1, 2, 0, 1, 5],
         [4, 1, 0, 1, 7],
         [1, 0, 3, 0, 5]
       ]

# [3, 0, 1, 4, 2],
# [8, 6, 4, 6, 3],
# [9, 8, 4, 7, 8], 
# [13, 9, 4, 8, 15], 
# [14, 9, 7, 8, 20]]
params = [ [2, 1, 4, 3], [1, 1, 2, 2], [1, 2, 2, 4] ]


def NumMatrix(grid, row1, col1, row2, col2):
    rows = len(grid)
    cols = len(grid[0])

    ps = [ [0 for _ in range(cols)] for _ in range(rows) ]

    for r in range(rows):
        for c in range(cols):
            if r == 0: 
                ps[r][c] = grid[r][c]
            else:
                ps[r][c] = grid[r][c] + ps[r-1][c]
    print(ps)
    total_sum = 0
    for col in range(col1, col2+1):
        if row1 != 0:
            total_sum += ps[row2][col]-ps[row1-1][col] 
        else:
            total_sum += ps[row2][col]
    return total_sum

for row1, col1, row2, col2 in params:
    print(NumMatrix(grid, row1, col1, row2, col2))


def possibleToStamp(grid, stampHeight, stampWidth): 
    rows = len(grid)
    cols = len(grid[0])

    stampedGrid = [[0 for _ in range(cols)] for _ in range(rows)]
    
    def checkSubMatrix(r,c):
        for rr in range(stampHeight):
            new_r = r+rr
            for cc in range(stampWidth):
                new_c = c+cc
                if new_r < 0 or new_r >= rows or new_c < 0 or new_c>=cols or grid[new_r][new_c]:
                    return False
        return True


    for r in range(rows): 
        for c in range(cols): 
            if grid[r][c]:
                stampedGrid[r][c] = -1 
            else:
                if checkSubMatrix(r,c):
                    for rr in range(stampHeight):
                        for cc in range(stampWidth):
                            stampedGrid[r+rr][c+cc] += 1
    print(stampedGrid)
                
    for r in range(rows):
        for c in range(cols): 
            if stampedGrid[r][c] != -1:
                if stampedGrid[r][c] == 0:
                    return False
    return True

grid = [[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0]]
stampHeight = 4
stampWidth = 3

grid = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
stampHeight = 2
stampWidth = 2

print( possibleToStamp(grid, stampHeight, stampWidth) )


def mergeSort(arr):

    inv_count = 0 
    if len(arr) > 1: 
        mid = len(arr)//2

        L = arr[:mid]
        R = arr[mid:]

        inv_count += mergeSort(L)
        inv_count += mergeSort(R)

        i = j = k = 0 
        while i < len(L) and j < len(R): 
            if L[i] < R[j]: 
                arr[k] = L[i]
                i=i+1
            else:
                inv_count += len(L)-i
                arr[k] = R[j]
                j=j+1 
            k=k+1
        
        while i < len(L):
            arr[k] = L[i]
            i+=1 
            k+=1 
        while j < len(R): 
            arr[k] = R[j]
            j+=1 
            k+=1

    return inv_count

arr = [1, 20, 6, 4, 5]
inv_count = mergeSort(arr)
print(arr)
print(inv_count)



print("============================================\n")
arr = [3,5,8,9,11]
def func(x):
    print(x)
    return True
print( bisect_left(arr, 7, 0, len(arr), key=lambda x: x<7 ))
print( bisect_right(arr, 7, 0, len(arr)))


def longestValidParentheses( s):
    maxlen = 0
    stack = [-1]
    for i,v in enumerate(s):
        if v == "(":
            stack.append(i)
        if v == ")":
            stack.pop()
            if len(stack): 
                maxlen = max(i-stack[len(stack)-1], maxlen)
            else:
                stack.append(i)
    return maxlen

print( longestValidParentheses(")))()") )

prices = [51, 56, 56, 58, 60, 59, 54, 57, 52, 48]

trend = [] 
i = 0
for i in range(len(prices)-1): 
    j = i+1 
    if prices[j] > prices[i]:
        trend.append(1)
    elif prices[j] < prices[i]:
        trend.append(-1)
    else:
        trend.append(0)
print(trend)

buyIndicator  = [1,1]
sellIndicator = [-1, -1, 1]

def solution(prices, buyIndicator, sellIndicator):
    # prices is a list of prices.
    # buyIndicator is a list of arbitrary length, 1s and -1, indicating moves up and down.
    # sellIndicator is of the same format as buyIndicator.
    buy_trend = deque()
    sell_trend = deque()
    position = [0]
    for i in range(len(prices)-1):
        j = i+1
        if prices[j] == prices[i]:
            position.append(0)
            continue
        if prices[j]-prices[i] > 0: 
            buy_trend.append(1)
            sell_trend.append(1)
        else:
            buy_trend.append(-1)
            sell_trend.append(-1)
        if len(buy_trend) == len(buyIndicator) and list(buy_trend) == buyIndicator:
            position.append(position[-1]+1)
        elif len(sell_trend) == len(sellIndicator) and list(sell_trend) == sellIndicator:
            position.append(position[-1]-1)
        else:
            position.append(position[-1])

        if len(buy_trend) >= len(buyIndicator):
            buy_trend.popleft()
        if len(sell_trend) >= len(sellIndicator):
            sell_trend.popleft()
        
    return position

solution(prices, buyIndicator, sellIndicator)

# Input
# ["MKAverage", "addElement", "addElement", "calculateMKAverage", "addElement", "calculateMKAverage", "addElement", "addElement", "addElement", "calculateMKAverage"]
# [[3, 1], [3], [1], [], [10], [], [5], [5], [5], []]
# Output
# [null, null, null, -1, null, 3, null, null, null, 5]

# Explanation
# MKAverage obj = new MKAverage(3, 1); 
# obj.addElement(3);        // current elements are [3]
# obj.addElement(1);        // current elements are [3,1]
# obj.calculateMKAverage(); // return -1, because m = 3 and only 2 elements exist.
# obj.addElement(10);       // current elements are [3,1,10]
# obj.calculateMKAverage(); // The last 3 elements are [3,1,10].
#                           // After removing smallest and largest 1 element the container will be [3].
#                           // The average of [3] equals 3/1 = 3, return 3
# obj.addElement(5);        // current elements are [3,1,10,5]
# obj.addElement(5);        // current elements are [3,1,10,5,5]
# obj.addElement(5);        // current elements are [3,1,10,5,5,5]
# obj.calculateMKAverage(); // The last 3 elements are [5,5,5].
#                           // After removing smallest and largest 1 element the container will be [5].
#                           // The average of [5] equals 5/1 = 5, return 5

import  heapq

class MKAverage(object):

    def __init__(self, m, k):
        self.arr = []
        self.q = deque()
        self.m = m 
        self.k = k 
        
    def addElement(self, num):
        """
        :type num: int
        :rtype: None
        """
        self.arr.append(num)
        self.q.append(num)
        if len(self.q) > self.m:
            self.q.popleft()
        print(self.arr)
        print(self.q)
        

    def calculateMKAverage(self):
        """
        :rtype: int
        """
        if len(self.arr) < self.m:
            return -1
        temp = sorted(list(self.q))
        print(temp)
        elements = temp[self.k:len(temp)-self.k]
        print(elements)
        return sum(elements)//len(elements)
        


        

# Your MKAverage object will be instantiated and called as such:
obj = MKAverage(3, 1)
obj.addElement(3) 
obj.addElement(1)  
obj.calculateMKAverage() 
obj.addElement(10)  
obj.calculateMKAverage()
                          
                          
obj.addElement(5)        
obj.addElement(5)        
obj.addElement(5)        
obj.calculateMKAverage()
                          
                        


def maximumScore(scores, edges): 
    
    adjList = defaultdict(list)

    for src, dest in edges: 
        adjList[src].append(dest)
        adjList[dest].append(src)

    print(adjList)
    maxSum = [-1]
    def dfs(i, currPath, visited): 
        for neighbors in adjList[i]: 
            if neighbors not in visited:
                visited.add(neighbors)
                dfs(neighbors, currPath+[neighbors], visited)
                visited.remove(neighbors)
        if len(currPath)==4:
            print(currPath)
            currSum = 0
            for i in currPath: 
                currSum += scores[i]
            maxSum[0] = max(maxSum[0], currSum)
            

    for node in adjList: 
        visited = set()
        visited.add(node)
        dfs(node, [node], visited)

    print(maxSum[0])


scores = [18,6,4,9,8,2]
edges= [[0,1],[0,2],[0,3],[0,4],[0,5],[1,2],[1,3],[1,4],[1,5],[2,3],[2,4],[2,5],[3,4],[3,5],[4,5]]


# scores = [9,20,6,4,11,12]
# edges = [[0,3],[5,3],[2,4],[1,3]]
# maximumScore(scores, edges)


# defaultdict(<class 'list'>, {0: [1, 2, 3, 4, 5], 1: [0, 2, 3, 4, 5], 2: [0, 1, 3, 4, 5], 3: [0, 1, 2, 4, 5], 4: [0, 1, 2, 3, 5], 5: [0, 1, 2, 3, 4]})
# [0, 1, 2, 3]
# [1, 0, 2, 3]
# [2, 0, 1, 3]
# [3, 0, 1, 2]
# [4, 0, 1, 2]
# [5, 0, 1, 2]



def palindromePairs(words): 

    result = [] 
    d = defaultdict(int)
    empty_word_idx = None
    for i, word in enumerate(words):
        if len(word): 
            d[word] = i
        else:
            empty_word_idx = i
        
    for word in d:
        reversed_word = word[::-1]
        if word == reversed_word and empty_word_idx:
            result.append([d[word], empty_word_idx])
            result.append([empty_word_idx, d[word]])
        elif word!=reversed_word and reversed_word in d:
            result.append([d[word], d[reversed_word]])
        else:
            for j in range(1,len(word)+1):
                pre_j = word[:j] 
                reversed_pre_j = pre_j[::-1]
                post_j = word[j:]
                reversed_post_j  = post_j[::-1]
                if reversed_pre_j in d and post_j == reversed_post_j:
                    result.append([d[word], d[reversed_pre_j]])
                if reversed_post_j in d and pre_j == reversed_pre_j:
                    result.append([d[reversed_post_j], d[word]])
    
    return result
    
print(palindromePairs(["abcd","dcba","lls","s","sssll"]))
print(palindromePairs(["bat","tab","cat"]))
print(palindromePairs(["a",""]))
print(palindromePairs(["ba","abc"]))


def fullJustify(words, maxWidth):
    result = []
    line = ""
    i = 0

    def fill_spaces(line):
        line = line.strip()
        line_list = line.split(" ")
        unused_spaces = maxWidth-len(line)
        number_of_spaces = len(line_list)-1 
        list_number_of_spaces = [" "]*number_of_spaces
        i = 0 
        while unused_spaces:
            list_number_of_spaces[i]+=" "
            i+=1
            if i == number_of_spaces:
                i = 0                  
            unused_spaces-=1
        new_list = []
        for i in range(len(list_number_of_spaces)):
            line_list[i]+=list_number_of_spaces[i]
            # new_list.append(word)
        line = "".join(line_list)
        return line


    def add_spaces(line): 
        unused_space = maxWidth - len(line)
        spaces = ""
        for j in range(unused_space):
            spaces+=" "
        return line+spaces

    while i < len(words):
        if len(line) + len(words[i]) <= maxWidth:
            line += words[i]
            if len(line) == maxWidth:
                result.append(line)
                line = ""
                i+=1
                continue
            elif len(line) < maxWidth:
                line += " "
            i+=1
            if i == len(words) and len(line) <= maxWidth:
                line = add_spaces(line)
                result.append(line)
        else:
            line = fill_spaces(line)
            result.append(line)
            line = ""
            


    return result


words = ["Science","is","what","we","understand","well","enough","to",
        "explain","to","a","computer.","Art","is","everything","else","we","do"]
maxWidth = 20 

words = ["This", "is", "an", "example", "of", "text", "justification."]
maxWidth = 16
result = fullJustify(words, maxWidth)
print(result)



def minRefuelStops(target, startFuel, stations): 

    def f( i, fuelLeft, distanceLeft, currPath):
        if i >= len(stations) and fuelLeft >= 0:
            print(currPath)
            return 0
        
        if distanceLeft <= 0:
            print(currPath)
            return 0
        if distanceLeft <= fuelLeft:
            print(currPath)
            return 0
        if i > 0 and len(currPath):
            fuelLeft = fuelLeft-(stations[i][0]-stations[currPath[-1]][0])
        else:
            fuelLeft = fuelLeft-stations[i][0]
        if fuelLeft < 0: 
            return float("inf")
        if i == 1 or i == 2:
            stop = float("inf")
        else:
            stop = 1+f(i+1, fuelLeft+stations[i][1], target-stations[i][0], currPath+[i])
        dont_stop = 0 + f( i+1, fuelLeft, target-stations[i][0], currPath)
        return min(stop, dont_stop)

    min_stops = f(0, startFuel, target, [])
    return min_stops 

target = 100
startFuel = 10
stations = [[10,60],[20,30],[30,30],[60,40]]
# print( minRefuelStops(target, startFuel, stations) )


def findInMountainArray(arr, target): 
    def findM(arr):
        l = 0 
        r = len(arr)-1
        while l <= r: 
            m = (l+r)//2
            if m == 0 or m == len(arr):
                return m 
            if arr[m-1] < arr[m] > arr[m+1]: 
                return m
            elif arr[m-1] < arr[m] < arr[m+1]: 
                l = m 
            else:
                r = m
            
    def findTarget(nums, target):
        l = 0 
        r = len(nums)-1
        while l <= r:
            mid = (l+r)//2
            if nums[mid] == target:
                return mid 
            elif (nums[mid] < target):
                l = mid+1 
            else:
                r = mid-1
        print(nums[:mid])
        print(nums[mid+1:])
        print(l,r)
        return None

    m = findM(arr)
    print(m)
    leftArray = arr[:m+1]
    left = findTarget(leftArray, target)
    rightArray = arr[m+1:]
    print( leftArray )
    print( rightArray )
    right = findTarget(rightArray[::-1], target)
    if left == None and right == None:
        return -1
    if left == None: 
        return right
    else:
        return left 

print( findInMountainArray([1,2,3,4,5,3,1], 3) )
from collections import Counter 

def rearrangeString(s, k)->str: 
   
    result = []

    c = Counter(s)
    print(c)
    
    while len(c):
        print(c.most_common(1))
        print(len(c))
        if len(c) < k and c.most_common(1)[0][1] > 1: 
            return ""
        list_letters = c.most_common(k)
        
        print(list_letters)
        for letter, count in list_letters: 
            result.append(letter)
            count = count-1
            c[letter] = count
            if count <= 0: 
                del c[letter]
    if len(result) == len(s):
        return "".join(result)
    else:
        return ""       
        
print( rearrangeString("aaabc", 3) )

result = []

def wordSearch(board, words): 
    rows = len(board)
    cols = len(board[0])


    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]

    def dfs(r, c, idx, currWord, word):
        if currWord == word:
            return True
        for i in range(len(dr)): 
            rr = r + dr[i]
            cc = c + dc[i]
            if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
                continue
            if (rr,cc) in visited or board[rr][cc] != word[idx]:
                continue
            visited.add((rr,cc))
            if dfs(rr,cc, idx+1, currWord+board[rr][cc], word):
                return True
            else:
                visited.remove((rr,cc))
        return False
            

    for word in words: 
        for r in range(rows): 
            for c in range(cols): 
                if board[r][c] == word[0]:
                    visited = set()
                    visited.add((r,c))
                    if dfs(r,c, 1, word[0], word):
                        result.append(word)

    return result

 
board = [["o","a","a","n"],
         ["e","t","a","e"],
         ["i","h","k","r"],
         ["i","f","l","v"]]
words = ["oath","pea","eat","rain"]
print( wordSearch(board, words ) )

class TrieNode(object): 
    def __init__(self): 
        self.children = defaultdict(TrieNode)
        self.ends_here = False

def createTrie(words): 
    root = TrieNode()
    for word in words:
        curr = root
        for l in word:
            if l not in curr.children:
                curr.children[l] = TrieNode()
            curr = curr.children[l]
        curr.ends_here = True
    return root

def searchSuggestions(word, root): 
    suggested_words = [] 
    
    def dfs(curr, word_so_far): 
        if curr.ends_here:
            suggested_words.append( word_so_far )

        for letter in curr.children:
            dfs(curr.children[letter], word_so_far+letter)

    curr = root
    for letter in word:
        if letter not in curr.children:
            return False 
        curr = curr.children[letter]
    
    dfs(curr, word)
    return suggested_words

def searchWordinTrie(root, word):
    curr = root
    for letter in word:
        if letter not in curr.children:
            return False 
        curr = curr.children[letter]
    if curr.children: 
        return True
    else:
        return False

def wordSearch2(board, words): 
    rows = len(board)
    cols = len(board[0])

    root = createTrie(words)
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]

    def back_track(r,c, word_so_far):
        if word_so_far in words:
            result.append(word_so_far)
            
        if not searchWordinTrie(root, word_so_far):
            return 
        for i in range(4):
            rr = r + dr[i]
            cc = c + dc[i]
            if rr < 0 or rr >= rows or cc < 0 or cc >= cols: 
                continue
            back_track(rr, cc, word_so_far+board[r][c])
            
    for r in range(rows): 
        for c in range(cols): 
            if board[r][c] in root.children: 
                back_track(r,c, board[r][c])
    return result


def backTrackExample(board, words): 
    rows = len(board)
    cols = len(board[0])
    root = createTrie(words)
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]
    result = []
    def back_track(r,c, word_so_far, visited):
        if len(word_so_far) == 5:
            result.append(word_so_far)
            return 
        for i in range(4):
            rr = r + dr[i]
            cc = c + dc[i]
            if rr < 0 or rr >= rows or cc < 0 or cc >= cols: 
                continue
            if (rr,cc) in visited:
                continue
            visited.add((rr,cc))
            back_track(rr, cc, word_so_far+board[rr][cc], visited)
            visited.remove((rr,cc))

    for r in range(rows): 
        for c in range(cols):
            visited = set() 
            if board[r][c] in root.children:
                visited.add((r,c)) 
                back_track(r,c, board[r][c], visited)
    print(result)

# backTrackExample(board, words)

print( wordSearch2(board, words) )



def priorityQ(boxes): 
    
    heapq.heapify(boxes)
    sorted_boxes = []
    while len(boxes):
        sorted_boxes.append(heapq.heappop(boxes))
    
    print(sorted_boxes)
    @lru_cache
    def f(i, currMaxWidth, currMaxHeight):
        if (i, currMaxWidth, currMaxHeight) in d:
            return d[(i,currMaxWidth, currMaxHeight)] 
        if i >= len(sorted_boxes):
            return 0
        
        if currMaxWidth and currMaxHeight and (sorted_boxes[i][0] <= currMaxWidth \
            or sorted_boxes[i][1] <= currMaxHeight):
           d[(i, currMaxWidth, currMaxWidth)]  = f(i+1, currMaxWidth, currMaxHeight)
        else:
            pick = 1 + f( i+1, sorted_boxes[i][0], sorted_boxes[i][1])
            not_pick = f(i+1, currMaxWidth, currMaxHeight)
            d[(i, currMaxWidth, currMaxWidth)] =  max(pick, not_pick)
        return d[(i, currMaxWidth, currMaxWidth)]

    d = {}
    result = f(0, None, None)
    print(result)
    return result

boxes = [[5,4],[6,4],[6,7],[2,3]]

priorityQ(boxes)


def lenOfLongestIncreasingSubsequence(nums): 

    def f(i, currMax, prevIdx):
        if i >= len(nums):
            return 0
        not_take = f( i+1, currMax, prevIdx)
        take = 0
        if i == -1 or nums[i] > currMax: 
            take = 1+ f( i+1, nums[i], i)
        return max(take, not_take)
        
    return f(0, float("-inf"), -1)

nums = [10, 9, 2,5,3,7,101,18, 8, 9]
print(lenOfLongestIncreasingSubsequence(nums))


def oddEvenJumps(arr): 

    nextSmaller = [None]*len(arr) 
    nextGreater = [None]*len(arr)

    stack = []
    for i in range(len(arr)-1, -1, -1): 
        while stack and arr[stack[-1]] < arr[i]:
            stack.pop()
        if len(stack): 
            nextGreater[i] = stack[-1]
        else:
            nextGreater[i] = None
        stack.append(i)
    
    nextGreater[-1] = len(arr)-1
    print(nextGreater)
    
    stack = []
    for i in range(len(arr)-1, -1, -1): 
        while stack and arr[stack[-1]] > arr[i]:
            stack.pop()
        if len(stack): 
            nextSmaller[i] = stack[-1]
        else:
            nextSmaller[i] = None
        stack.append(i)
    nextSmaller[-1] = len(arr)-1

    print(nextSmaller)
    result = []
    for i in range(len(arr)):
        jump_idx = i
        step = 0
        
        while jump_idx != None:  
            if step%2 == 1: 
                jump_idx = nextSmaller[jump_idx]
            else:
                jump_idx = nextGreater[jump_idx]
            if jump_idx == len(arr)-1:
                result.append(i)
                break
            step +=1 
    
    return result

arr = [1,2,3,2,1,4,4,5]
print( oddEvenJumps(arr)   )


 