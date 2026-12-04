from collections import defaultdict, deque, Counter
import heapq
import sys

INT_MAX = pow(2,31)-1
INT_MIN = -pow(2,31)
def atoi(word):
  result = 0
  # remove leading and trailing spaces
  word = word.strip(' ')
  word = word.lstrip(' ')
  # word can have negative sign, if so just continue with next
  # char and eventually return the result as negative 

  # what if word has '.' or 'e' portions? should we ignore rest and 
  # only return integer portion or error out as invalid input 
  print(word)

  negative= False
  for idx, c in enumerate(word):
    if idx == 0 and word[idx] == '-':
      negative = True
    else:
      if word[idx].isdigit():
        digit = int(word[idx])
        result = result*10+int(digit)
        if (result > INT_MAX // 10) or (result == INT_MAX //10 and digit>INT_MAX/10):
          result = INT_MAX if not negative else INT_MIN
      else:
        break

  return -1*result if negative else result

print(atoi("   -42"))
print(INT_MAX)
print(INT_MIN)

# 2 Medium - Integer to Roman 

def IntegerToRoman(num):
  d = { "M":1000, "CM":900, "D":500, "CD":400, 
        "C":100, "XC":90, "L":50, "XL":40, 
        "X":10, "IX":9, "V":5, "IV":4, "I":1 
      }
  result = ""
  while num > 0:
    for key, value in d.items():
      if num >= d[key]:
        result = result+key
        num = num - value
        break
  
  return(result)

print(IntegerToRoman(1994))
print(IntegerToRoman(58))
print(IntegerToRoman(3))

# Medium - Group Anagrams togather 

def groupAnagrams(strs):
  d = defaultdict(list)
  result = []
  for s in strs:
    sorted_s = str(sorted(s))
    d[sorted_s].append(s)
    
  for key, values in d.items():
    result.append(values)

  print(result)

groupAnagrams(["eat","tea","tan","ate","nat","bat"])
groupAnagrams([""])


# Medium - Merge Intervals 

def mergeIntervals(intervals):
  mergedIntervals = [] 
  intervals = sorted(intervals)

  for curr in intervals:
    curr_start, curr_end = curr
    while len(mergedIntervals) and curr_start <= mergedIntervals[-1][1]:
      top_start, top_end  = mergedIntervals.pop()
      curr = [min(top_start, curr_start), max(top_end, curr_end)]
    mergedIntervals.append(curr)
  
  return mergedIntervals

print(mergeIntervals([[1,3],[2,6],[8,10],[15,18]]))
print(mergeIntervals([[1,4],[4,5]]))

# [ A B C E 
#   S F C S 
#   A D E E ]

# ABCCED

def wordSearch(board, word):
  rows = len(board)
  cols = len(board[0])

  def explore_neighbors(r, c, rows, cols, visited, word, idx):
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]
    if idx == len(word):
      return True
    for i in range(4):
      rr = r+dr[i]
      cc = c+dc[i]
      if rr < 0 or cc < 0 or rr >= rows or cc >=cols:
        continue 
      if visited[rr][cc] == 1 or board[rr][cc]!=word[idx]:
        continue 
      if board[rr][cc] == word[idx]:
        visited[rr][cc] = 1
        if explore_neighbors(rr, cc, rows, cols, visited, word, idx+1):
          return True 
        else:
          visited[rr][cc] = 0

  for r in range(rows):
    for c in range(cols):
      if board[r][c] == word[0]:
        visited = [[0 for _ in cols] for _ in rows]
        visited[r][c] = 1
        if explore_neighbors(r, c, rows, cols, visited, word, 0):
          return True
  return False



def word_search(board, word):
  rows = len(board)
  if rows:
    cols = len(rows[0])

  visited = [[0 for _ in cols] for _ in rows]

  def explore_neighbors(r, c, rows, cols, word, idx):
    if idx >= len(word):
      return True
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]
    for i in range(4):
      rr = r + dr[i]
      cc = c + dc[i]
      if rr < 0 or cc < 0 or rr >= rows or cc >= cols or visited[rr][cc] == 1:
        continue
      
      if board[rr][cc] == word[idx]:
        visited[rr][cc] = 1
        if explore_neighbors(rr, cc, rows, cols, word, idx+1):
          return True
        else:
          visited[rr][cc] = 0
      return False

  for r in rows:
    for c in cols:
      if board[r][c] == word[0]:
        visited[r][c] = 1
        if explore_neighbors(r,c, rows, cols, word, 0):
          return True
  return False

class Node(object):
  def __init__(self, val, left=None, right=None):
    self.val = val
    self.left = left
    self.right = right

def createTree(arr, i, root, n):
  if i < n:
    if arr[i] != None:
      root = Node(arr[i])
      root.left = createTree(arr, 2*i+1, root.left, n)
      root.right = createTree(arr, 2*i+2, root.right, n)
  return root 

def levelOrderTraversal(root):
  if not root:
    return None
  q = deque()
  q.append(root)
  result = []
  while q:
    p = [] 
    for i in range(len(q)):
      node = q.popleft()
      p.append(node.val)
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
    result.append(p)

  print(result)

def zigzagTraversal(root):
  if not root:
    return None
  q = deque()
  q.append(root)
  result = []
  depth = 0 
  while q:
    p = []
    for i in range(len(q)):
      node = q.popleft()
      p.append(node.val)
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
    if depth%2:
      p.reverse()
    result.append(p)
    depth += 1

  print(result)


arr = [3,9,20,None,None,15,7]
root = createTree(arr, 0, None, len(arr))
levelOrderTraversal(root)
zigzagTraversal(root)


def CanCompleteCircuit(gas, cost):
  total_tank = 0 
  current_tank = 0
  for i in range(len(gas)):
    total_tank += gas[i]-cost[i]
    current_tank += gas[i]-cost[i]
    if current_tank < 0:
      set_start = i+1
      current_tank = 0
  if total_tank >= 0:
    return set_start
  else:
    return -1


# approach1 : go over every word in wordDict
# check if it matches from current idx to len of word 
# 



def word_break(s, wordDict):
 
  def helper(s, wordDict, memo):
    if not(len(s)):
      return True
    if s in memo:
      return memo[s]
    for word in wordDict: 
      if len(word) <= len(s) and word == s[0:len(word)] and helper(s[len(word):], wordDict, memo):
        memo[s] = True
        return True
    memo[s] = False
    return False
    
  memo = defaultdict(bool)
  return helper(s, wordDict, memo)

def word_break_dp(s, wordDict):
  dp = [False]*(len(s)+1)
  memo = {}
  dp[-1] = True
  for i in range(len(dp)-2, -1, -1):
    if s[i:] in wordDict or (s[i] in wordDict and dp[i+1]):
      dp[i]=True
      memo[i] = True
    else:
      for j in memo:
        if s[i:j] in wordDict:
          dp[i] = True
          break
      memo[i] = True  
      
  return dp[0]



s = "catsandog"
wordDict = ["cats","dog","sand","and","cat"]

print(word_break_dp(s, wordDict))


class LRUCache(object):
  def __init__(self, capacity):
    self.d = defaultdict(int)
    self.q = deque()
    self.capacity = capacity
    pass

  def get(self, key):
    if key in self.d:
      self.q.remove(key)
      self.q.appendleft(key)
      print(self.d)
      print(self.q)
      return self.d[key]
    else:
      return -1
    

  def put(self, key, value):
    if key in self.d:
      self.get(key)
    if len(self.q) >= self.capacity:
      self.d.pop(self.q.pop())
    self.q.appendleft(key)
    self.d[key] = value 
    print(self.d)
    print(self.q)


lRUCache = LRUCache(2);
lRUCache.put(1, 1)
lRUCache.put(2, 2)
print(lRUCache.get(1))
lRUCache.put(3, 3)
print(lRUCache.get(2))
lRUCache.put(4, 4)
print(lRUCache.get(1))
print(lRUCache.get(3))
print(lRUCache.get(4))


def numberOfIslands(board):
  rows = len(board)
  cols = len(board[0])

  def explore_neighbors(r, c, rows, cols, board):
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]
    for i in range(4):
      rr = r+dr[i]
      cc = c+dc[i] 
      if rr < 0 or cc < 0 or rr >= rows or cc >=cols or board[rr][cc]=="0":
        continue
      if board[rr][cc] == "1":
        board[rr][cc] = "0"
        explore_neighbors(rr, cc, rows, cols, board)
    
  number_of_islands = 0
  for r in range(rows):
    for c in range(cols):
      if board[r][c] == "1":
        board[r][c] = "0"
        number_of_islands += 1
        explore_neighbors(r,c,rows, cols, board)

  return number_of_islands

grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]

grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
print(numberOfIslands(grid))

intervals = [[0,30],[5,10],[15,20]]

# 0 ---------------------------------------- 30 
#       5 -------- 10 
#                       15----------20

#     20  
#     30 

# max_size_hq = 2 
from heapq import heapify, heappush, heappop, heappushpop, merge 

def meeting_rooms(intervals):
  intervals = sorted(intervals)
  print(intervals)
  h = []
  heapq.heapify(h)
  min_number_of_rooms = 0
  for interval in intervals:
    start, end = interval
    if len(h) and h[0] < start:
      heappushpop(h, end)
    else:
      heappush(h, end)
    min_number_of_rooms= max(min_number_of_rooms, len(h))
  return min_number_of_rooms

print(meeting_rooms(intervals))



class TicTacToe(object):
  
    def __init__(self, n):
        """
        :type n: int
        """
        self.rows = [0]*n
        self.cols = [0]*n
        self.size = n
        self.left_diagonal= [(i,i) for i in range(n)]
        self.right_diagonal = [(i,n-1-i) for i in range(n)]
        self.sum_left_diagonal = 0
        self.sum_right_diagonal = 0
        self.board = [[0 for _ in range(n)] for _ in range(n) ]
            
        print(self.left_diagonal)
        print(self.right_diagonal)

    def move(self, row, col, player):
        """
        :type row: int
        :type col: int
        :type player: int
        :rtype: int
        """
        if player%2:
          val = 1 
        else:
          val = -1
        self.rows[row] += val
        self.cols[col] += val
        if (row, col) in self.left_diagonal:
          self.sum_left_diagonal += val
        if (row, col) in self.right_diagonal:
          self.sum_right_diagonal += val 
        
        self.board[row][col] = val
        # for r in range(self.size):
        #   for c in range(self.size):
        #     print(self.board[r][c], end=" ")
        #   print(end="\n")

        if self.rows[row] == self.size or self.cols[col] == self.size or \
           self.sum_right_diagonal == self.size or self.sum_left_diagonal == self.size:
          return 1
        elif self.rows[row] == -self.size or self.cols[col] == -self.size or \
           self.sum_right_diagonal == -self.size or self.sum_left_diagonal == -self.size:
          return 2
        return 0



# Your TicTacToe object will be instantiated and called as such:
input = [[3], [0, 0, 1], [0, 2, 2], [2, 2, 1], [1, 1, 2], [2, 0, 1], [1, 0, 2], [2, 1, 1]]

input = [[2],[0,0,2],[1,1,1],[0,1,2]]
# ["TicTacToe","move","move","move"]
input = [[3],[1,1,2],[0,2,2],[2,0,2]]


for i in input:
  if len(i) == 1:
    obj = TicTacToe(i[0])
  else:
    print(obj.move(i[0],i[1],i[2]))


def getModifiedArray(n, updates):
  updates = sorted(updates)
  disjoint_intervals = []
  if len(updates) < 2:
    disjoint_intervals = updates
  else:
    disjoint_intervals.append(updates[0])
  for i in range(1, len(updates)):
    start, end, value = updates[i]
    top_start, top_end, top_value = disjoint_intervals.pop()
    if top_start <= start <= top_end:
      disjoint_intervals.append([top_start, start-1, top_value])
      
      if top_end<end:
        disjoint_intervals.append([start, top_end, value+top_value])
        disjoint_intervals.append([top_end+1, end, value])
      else:
        disjoint_intervals.append([start, end, value+top_value])
        disjoint_intervals.append([end+1, top_end, top_value])
    else:
      disjoint_intervals.append([top_start, top_end, top_value])
      disjoint_intervals.append([start, end, value])

  print(disjoint_intervals)

def get_modified_array(n, updates):
  result = [0]*n
  for start,end,inc in updates:
    result[start] += inc
    if end+1 < n:
      result[end+1] -= inc
  for i in range(1,n):
    result[i] = result[i-1]+result[i]
  
  print(result)


get_modified_array(10, [[2,4,6],[5,6,8],[1,9,-4]])

grid = [["X","X","X","X","X","X"],
        ["X","*","O","O","O","X"],
        ["X","O","O","#","O","X"],
        ["X","X","X","X","X","X"]]

def get_food(grid):
  
  rows = len(grid)
  cols = len(grid[0])
  sr = -1 
  sc = -1 
  rq = deque()
  cq = deque()

  for r in range(rows):
    for c in range(cols):
      if grid[r][c] == "*":
        sr = r 
        sc = c
  move_count = 0 
  nodes_left_in_layer = 1
  nodes_in_next_layer = 0

  reached_end = False

  visited = [[0 for _ in range(cols)] for _ in range(rows)]

  def explore_neighbors(r, c, rq, cq, nodes_in_next_layer):
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]
    for i in range(4):
      rr = r + dr[i]
      cc = c + dc[i]
      if rr < 0 or cc < 0 or rr >= rows or cc >=cols:
        continue
      if visited[rr][cc] or grid[rr][cc] == "X":
        continue
      rq.append(rr)
      cq.append(cc)
      visited[rr][cc] = True
      nodes_in_next_layer +=1 
    return nodes_in_next_layer

  rq.append(sr)
  cq.append(sc)
  visited[sr][sc] = True 
  while rq:
    r = rq.popleft()
    c = cq.popleft()

    if grid[r][c] == "#":
      reached_end = True
      break 
    nodes_in_next_layer = explore_neighbors(r,c,rq, cq, nodes_in_next_layer)

    nodes_left_in_layer -= 1
    if nodes_left_in_layer == 0:
      nodes_left_in_layer = nodes_in_next_layer
      nodes_in_next_layer = 0
      move_count += 1
  if reached_end:
    return move_count
  else:
    return -1

print(get_food(grid))

def updateMatrix(grid):
  rows = len(grid)
  cols = len(grid[0])
  q = deque()
  dist = [[float("inf") for _ in range(cols)] for _ in range(rows)]
  for r in range(rows):
    for c in range(cols):
      if grid[r][c] == 0:
        dist[r][c] = 0
        q.append((r,c))

  
  dr = [1, -1, 0, 0]
  dc = [0, 0, 1, -1]

  while len(q):
    r,c = q.popleft()
    for i in range(4):
      rr = r + dr[i]
      cc = c + dc[i]
      if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
        continue
      if dist[rr][cc] > dist[r][c] + 1:
        dist[rr][cc] = dist[r][c] + 1
        q.append((rr,cc))
  
  print(dist)


matrix = [[0,0,0],[0,1,0],[1,1,1]]
updateMatrix(matrix)


# [10,    2,       -5 ]
#  deque 

def asteriodCollision(ast):
  q = deque()
  i = 1
  q.append(ast[0])
  while i < len(ast):
    while len(q):
      temp = q.pop()
      if (temp > 0 and ast[i] > 0 ) or \
         (temp < 0 and ast[i] < 0 ) or \
         (temp < 0 and ast[i] > 0 ):
        q.append(temp)
        q.append(ast[i])
        break
      elif abs(temp) > abs(ast[i]):
        q.append(temp)
        break
      elif abs(temp) == abs(ast[i]):
        break
      else:
        q.append(ast[i])
        break
    i=i+1

  return list(q)
  
print(asteriodCollision([-2,-1,1,2]))

# aaabc 
# abaca -> possible 
# aaab -> not possible 
def reorganizestr(s):
  s = sorted(s)
  d = defaultdict(int)
  for c in s:
    d[c] += 1
  result = []
  
  for _ in range(len(s)):
    sorted_dict = sorted(d.items(), key=lambda x:x[1], reverse=True)
    for c, count in sorted_dict:
      if count:
        if not len(result) or result[-1]!= c:
          result.append(c)
          d[c] -= 1
          break
    if d[c] == 0:
      d.pop(c)

  print(result)
  if len(d):
    return ""
  else:
    return "".join(result)

print(reorganizestr("aaabc"))
print(reorganizestr("aaab"))
print(reorganizestr("vvvlo"))


def sumSubArrayMin(arr):
  l = len(arr)
  dp = [[0 for _ in range(l) ] for _ in range(l)]
  summ = 0 
  for i in range(l):
    for j in range(i,l):
      if j == i:
        dp[i][j] = arr[i]
      else:
        dp[i][j] = min( dp[i][j-1], arr[j])
      summ += dp[i][j]
  
  print(dp)
  return summ % 1000000007

# arr = [39,108,118,229,241,315,507,523,644,699,749,829,841,921,1072,1138,1175,1238,1341,1479,1542,1609,1651,1693,1799,1847,1888,1915,1979,2007,2028,2062,2068,2153,2205,2217,2273,2283,2347,2404,2485,2549,2654,2715,2813,2831,2866,2905,2931,2947,2988,3033,3061,3136,3246,3287,3381,3446,3512,3528,3630,3690,3714,3746,3820,3841,3894,3913,3972,3995,4023,4042,4137,4302,4364,4492,4535,4592,4699,4849,4882,4913,4972,5119,5151,5214,5279,5322,5360,5565,5699,5709,5757,5835,5899,5953,6109,6144,6207,6400,6523,6550,6615,6655,6702,6794,6814,6879,6900,6910,6996,7027,7062,7132,7254,7261,7340,7439,7484,7567,7586,7630,7726,7791,7998,8027,8118,8237,8290,8324,8327,8361,8377,8428,8488,8492,8507,8535,8586,8609,8630,8687,8808,8891,8956,8990,9038,9156,9256,9355,9378,9454,9467,9582,9614,9675,9693,9737,9785,9802,9837,9919,9939,9960,9987,10077,10091,10139,10276,10336,10409,10424,10507,10601,10755,10843,10890,10946,11071,11141,11155,11210,11338,11383,11418,11546,11564,11598,11671,11707,11817,11898,11946,11972,12112,12127,12170,12175,12252,12278,12336,12387,12401,12436,12469,12518,12583,12671,12728,12741,12810,12832,12964,13038,13105,13122,13195,13220,13251,13439,13631,13660,13737,13792,13858,13881,13937,13998,14024,14135,14183,14249,14274,14347,14420,14514,14562,14599,14701,14752,14820,14838,14848,14887,14976,15056,15132,15159,15227,15287,15317,15333,15342,15361,15465,15483,15734,15777,15808,15884,16061,16109,16134,16217,16298,16327,16336,16420,16440,16488,16609,16716,16750,16795,16825,16961,17028,17072,17122,17142,17163,17222,17246,17303,17322,17385,17492,17540,17571,17632,17641,17752,17819,17876,17895,18079,18107,18158,18200,18273,18312,18386,18415,18424,18505,18564,18643,18688,18701,18833,18855,18887,19067,19166,19214,19293,19455,19458,19532,19584,19665,19715,19831,19865,19906,19948,19968,19983,20033,20042,20061,20116,20223,20296,20388,20444,20556,20579,20615,20654,20770,20843,20881,20907,21025,21083,21118,21301,21392,21454,21531,21584,21626,21715,21780,21810,21825,21863,21952,21970,22010,22062,22140,22172,22206,22253,22321,22325,22344,22378,22437,22512,22542,22597,22658,22713,22823,22826,22897,22901,22949,23015,23068,23094,23160,23359,23382,23442,23496,23524,23589,23616,23675,23693,23765,23787,23916,23925,24070,24082,24122,24166,24182,24192,24221,24298,24325,24403,24470,24488,24507,24596,24663,24733,24787,24827,24863,24957,24986,25018,25038,25114,25155,25205,25254,25288,25303,25344,25392,25423,25503,25548,25639,25702,25742,25815,25871,25985,26046,26089,26135,26201,26241,26271,26293,26414,26567,26582,26640,26729,26776,26833,26863,26936,27058,27142,27219,27384,27425,27518,27551,27571,27626,27762,27801,27858,27878,27937,27952,27978,27994,28049,28071,28151,28281,28315,28393,28436,28478,28567,28587,28677,28690,28805,28851,28865,28993,29053,29100,29114,29154,29341,29559,29605,29635,29664,29741,29810,29858,29948,29976,29936,29820,29749,29724,29662,29623,29600,29413,29181,29137,29111,29068,29019,28934,28857,28839,28753,28688,28664,28581,28518,28458,28415,28366,28297,28223,28124,28067,28007,27980,27967,27944,27936,27877,27834,27763,27633,27587,27567,27542,27507,27408,27221,27143,27098,26952,26884,26845,26792,26769,26675,26627,26580,26416,26390,26293,26248,26239,26144,26114,26059,26002,25910,25818,25768,25717,25644,25626,25526,25477,25407,25346,25305,25294,25282,25239,25160,25139,25041,25021,24993,24984,24934,24839,24811,24780,24709,24656,24539,24499,24483,24436,24378,24303,24271,24206,24189,24181,24154,24119,24073,23954,23919,23865,23766,23696,23680,23640,23602,23537,23511,23461,23425,23371,23215,23151,23082,23035,23002,22943,22899,22829,22824,22814,22691,22614,22593,22516,22485,22420,22371,22341,22323,22268,22207,22194,22141,22109,22058,21991,21957,21946,21862,21816,21807,21770,21691,21608,21549,21468,21450,21352,21276,21086,21080,20921,20896,20864,20824,20699,20622,20592,20561,20460,20401,20306,20250,20214,20092,20053,20035,20009,19969,19965,19914,19867,19834,19809,19708,19629,19551,19482,19456,19381,19244,19212,19109,18971,18882,18855,18809,18700,18668,18632,18528,18472,18417,18388,18315,18299,18252,18160,18132,18081,17920,17891,17852,17811,17704,17637,17609,17557,17525,17401,17369,17320,17267,17244,17200,17162,17126,17090,17035,17018,16950,16800,16772,16741,16636,16541,16477,16432,16343,16329,16306,16239,16215,16114,16092,16047,15849,15798,15764,15685,15481,15370,15342,15337,15323,15304,15260,15198,15155,15128,15035,14914,14864,14846,14833,14794,14751,14677,14592,14529,14422,14410,14338,14254,14196,14160,14134,14004,13963,13901,13871,13827,13740,13687,13643,13516,13422,13222,13220,13142,13113,13092,13032,12844,12819,12801,12733,12683,12595,12557,12475,12463,12426,12395,12350,12305,12252,12244,12171,12154,12118,12077,11952,11910,11885,11777,11674,11640,11565,11563,11494,11394,11357,11241,11193,11147,11117,10962,10895,10861,10833,10624,10580,10496,10424,10392,10282,10262,10094,10078,10035,9981,9946,9938,9838,9810,9797,9747,9718,9689,9668,9582,9545,9462,9379,9365,9267,9184,9071,9013,8979,8892,8826,8785,8651,8615,8601,8538,8535,8503,8489,8464,8424,8375,8345,8327,8310,8268,8131,8047,8016,7982,7782,7636,7616,7585,7496,7465,7408,7322,7260,7133,7084,7041,7004,6962,6903,6900,6860,6810,6792,6659,6621,6608,6527,6402,6246,6203,6113,6044,5908,5896,5762,5720,5704,5672,5493,5349,5303,5231,5180,5140,5000,4933,4893,4881,4818,4604,4544,4511,4426,4359,4215,4124,4036,4002,3988,3963,3903,3868,3839,3748,3743,3709,3643,3558,3516,3484,3432,3379,3251,3140,3134,3058,3011,2981,2934,2923,2884,2849,2825,2793,2663,2613,2504,2477,2377,2323,2275,2245,2207,2154,2148,2063,2030,2019,2005,1926,1912,1888,1802,1719,1688,1610,1603,1492,1371,1327,1208,1162,1096,947,846,832,791,729,645,568,522,489,285,241,121,109,59]
# print(sumSubArrayMin(arr))


arr = [73,74,75,71,69,72,76,73] 
def increasing_temp(arr):
  result = [0]*len(arr) 
  stack = []
  # next greater 
  for i, curr_temp in enumerate(arr):
    print(f'{i} -> {curr_temp}')
    while len(stack) and curr_temp > arr[stack[-1]]:
      j = stack.pop()
      result[j] = i-j
    stack.append(i)
  return result
print(increasing_temp(arr))



def nextGreater(A):
    stack = []
    left = [0] * len(A)
    for i in range(len(A)-1,-1, -1):                 # Loop backwards 
        while(stack and stack[-1] < A[i]):        # Decreasing stack 
            stack.pop()
        if len(stack):
            left[i] = stack[-1]
        else: 
            left[i] = -1
        stack.append(A[i])
    return left

print(nextGreater(arr))

def previousGreater(A):
  stack = []
  left = [0] * len(A)
  for i in range(len(A)):                          # Loop forward 
    while(stack and stack[-1] < A[i]):   # Decreasing stack 
        stack.pop()
    if len(stack):
        left[i] = stack[-1]
    else: 
        left[i] = -1
    stack.append(A[i])
  return left


arr = [100, 80, 60, 70, 60, 75, 85]
print(previousGreater(arr))


class StockSpanner(object):
    def __init__(self):
        self.stack = []
        self.i = 1
      
    def next(self, price):
      while self.stack and self.stack[-1][1] < price:
        self.stack.pop()
      if len(self.stack):
        count = self.i - self.stack[-1][0]
      else:
        count = self.i
      self.stack.append((self.i, price))
      self.i += 1 
      return count

input = [[], [100], [80], [60], [70], [60], [75], [85]]
input = [[],[31],[41],[48],[59],[79]]
for i in input:
  if not len(i):
    obj= StockSpanner()
  else:
    print(obj.next(i[0]))
 


def SubArraySumMinimum(arr):
  
  g1 = [0]*len(arr)
  g2 = [0]*len(arr)
  # g1 is array of count of elements between current Index and previous smaller
  # g2 is array of count of elements between current Index and next smaller 

  #using monotonic stack logic we will find indexes of next greater and previous greater
  stack = []
  
  for i in range(len(arr)):
    while len(stack) and stack[-1][1] >= arr[i]:
      stack.pop()
    if len(stack):
      g1[i] = i-stack[-1][0]-1
    else:
      g1[i] = i
    stack.append((i, arr[i]))
  print(g1)

  stack = []
  for i in range(len(arr)-1, -1, -1):
    while len(stack) and stack[-1][1] > arr[i]:
      stack.pop()
    if len(stack):
      g2[i] = stack[-1][0]-i-1
    else:
      g2[i] = len(arr) - i - 1 
    
    stack.append((i, arr[i]))
  print(g2)
  

  result = 0 
  for i in range(len(g1)):
    result += arr[i]*(g1[i]+1)*(g2[i]+1)
  print(result)
  return result


SubArraySumMinimum([11,81,94,43,3])

import math

board = [
[-1,-1,-1,-1,-1,-1],
[-1,-1,-1,-1,-1,-1],
[-1,-1,-1,-1,-1,-1],
[-1,35,-1,-1,13,-1],
[-1,-1,-1,-1,-1,-1],
[-1,15,-1,-1,-1,-1]
]


# adj = {
# 1 : [2, 3, 4, 5, 6, 7]
# 2 : [3, 4, 5, 6, 7, 8]

# }
def make_adjacency_list(matrix):

  rows = len(matrix) 
  cols = len(matrix[0])
  n = int(math.sqrt(rows*cols))
  blocks = {}

  number = 1

  for r in range(rows-1, -1, -1): 
    for c in range(cols):
      if matrix[r][c] == -1:
        blocks[number] = number
      else:
        blocks[number] = matrix[r][c]

      number = number + 1  
  
  adj = defaultdict(list)
  print(n)
  number = 1
  for r in range(rows-1, -1, -1): 
    for c in range(cols):
      if number == n*n:
        break
      for i in range(1,7):
        if number+i > n*n:
          continue
        if matrix[r][c] == -1:
          adj[number].append(blocks[number+i])
      number += 1  


  print(adj)

  # bfs in matrix to reach board[5][]
  visited = defaultdict(bool)

  for i in adj:
    visited[i] = False
  
  q = deque()
  q.append((1,0))
  visited[1] = True
  count = 0
  while len(q):
    node, count = q.popleft()
    if node == n*n:
      break
    for neighbor in adj[node]:
      if visited[neighbor]:
        continue
      visited[neighbor] = True
      q.append((neighbor, count+1))

  print(count)

make_adjacency_list(board)


def KClosestPointsFromOrigin(arr, k):
  if len(arr) <= k:
    return arr
  def dist(x,y):
    return math.sqrt(x**2 + y**2)
  h = []
  heapq.heapify(h)
  for x,y in arr:
    heapq.heappush(h, (dist(x,y), (x,y)))
  result = []
  for i in range(k):
    _, cordinate = heapq.heappop(h)
    result.append(cordinate)
  return result

matrix = [[2,1,1],[1,1,0],[0,1,1]]

def orangeRotting(matrix):
  rows = len(matrix)
  cols = len(matrix[0])
  q = deque()
  good_oranges = 0
  visited = [[False for _ in range(cols)] for _ in range(rows)]

  for r in range(rows):
    for c in range(cols):
      if matrix[r][c] == 2:
        q.append((r,c))
        visited[r][c] = True
      if matrix[r][c] == 1:
        good_oranges+=1 
      
  print(good_oranges)
  count = 0 
  while len(q):
    if not good_oranges:
        return count
    for _ in range(len(q)):
      r, c = q.popleft()
      dr = [1, -1, 0, 0]
      dc = [0, 0, 1, -1]
      for i in range(4):
        rr = r+dr[i]
        cc = c+dc[i]
        if rr < 0 or cc < 0 or rr >= rows or cc >= cols or visited[rr][cc] or matrix[rr][cc] == 0:
          continue
        visited[rr][cc] = True 
        matrix[rr][cc] = 2
        good_oranges-=1
        q.append((rr,cc))
    count += 1
  
  print(count)
  return -1 if good_oranges else count

# matrix = [[2,1,1],[1,1,1],[0,1,2]]
print(orangeRotting(matrix))


def minSwaps(data):
  c = Counter(data)
  l = 0 
  r = c[1]-1
  # print(c[1])
  minCount = float("inf")
  countZeros = Counter(data[l:r+1])[0]
  for i in range(len(data)-c[1]+1):
    minCount= min(minCount, countZeros)
    if data[l] == 0 and countZeros != 0:
      countZeros -= 1
    l=l+1 
    r = r+1
    if r < len(data) and data[r] == 0:
      countZeros +=1
  return minCount

print(minSwaps([1,0,1,0,1]))
print(minSwaps([1,0,0,1,1,1]))


# [2,4,3,4]
# [3,-1,4,-1]
# [-1,-1,4,]
# 2+3 = 5 
# 5 + 4 = 9 
# Total is 14 

def ConnectSticks(sticks):
  heapq.heapify(sticks)
  total_cost = 0 
  while len(sticks)>1:
    cost = heapq.heappop(sticks)+heapq.heappop(sticks)
    total_cost += cost
    heapq.heappush(sticks, cost)
    
  return total_cost

print(ConnectSticks([3,7,1,10,8]))

class Trie(object):
    def __init__(self):
      self.children = defaultdict(Trie)
      self.is_end = False

def SearchSuggestionSystem( products, searchWord):
  words = sorted(products)
  root = Trie()
  for word in words:
    current = root 
    for letter in word:
      if letter not in current.children:
        node = Trie()
        current.children[letter] = node
      current = current.children[letter]
    current.is_end = True

  def dfs (node, curr_word, result):
    if len(result) >= 3:
      return 
    if node.is_end:
      result.append(curr_word)

    for k in node.children:
      dfs(node.children[k], curr_word+k, result)
  output = []
  for i in range(len(searchWord)):
    current = root
    result = []
    curr_word = ""
    j = 0
    while j <= i and current:
      l = searchWord[j]
      current = current.children[l]
      curr_word+=l
      j+=1 
    if current:
      dfs(current, curr_word, result)
    output.append(result)
  return output

products = ["mobile","mouse","moneypot","monitor","mousepad"]
searchWord = "mouse"


SearchSuggestionSystem(products, searchWord)

products = ["bags","baggage","banner","box","cloths"]
searchWord = "bags"
SearchSuggestionSystem(products, searchWord)

products = ["havana"]
searchWord = "havana"    

SearchSuggestionSystem(products, searchWord)


def postFix(s):
  operator = ["+", "-", "*", "/"]
  operand = {
    "0": 0,"1": 1,"2": 2,"3": 3,"4": 4,"5": 5,
    "6": 6,"7": 7,"8": 8,"9": 9
  } 
  stack = []
  for i in s:
    if i in operand:
      stack.append(operand[i])
    if i in operator:
      val2 = stack.pop()
      val1 = stack.pop()
      if i == "*":
        stack.append(val1*val2)
      if i == "+":
        stack.append(val1+val2)
      if i == "-":
        stack.append(val1-val2)
      if i == "/":
        stack.append(val1/val2)
  result = stack[-1]
  print(result)
  return int(result)

s = ["3","4","+","2","*","7","/"]
postFix(s)

import abc
from abc import ABC, abstractmethod
# from typing import List

# class Node(ABC):
#   def __init__(self, is_numeric, val, left, right):
#     self.is_numeric = is_numeric
#     self.val = val
#     self.left = left
#     self.right = right
  
#   def evaluate(self) -> int:
#     if self.is_numeric:
#       return self.val
#     else:
#       if self.val == "+":
#         return int(self.left.evaluate()+self.right.evaluate())
#       elif self.val == '-':
#         return int(self.left.evaluate()-self.right.evaluate())
#       elif self.val == '*':
#         return int(self.left.evaluate()*self.right.evaluate())
#       elif self.val == '/':
#         return int(self.left.evaluate()/self.right.evaluate())
    
# class TreeBuilder(object):

#   def buildTree(self, postfix: List[str])-> Node:
#     node_stack = [] 
#     for c in postfix:
#       if c.isnumeric():
#         node = Node(True, int(c), None, None)
#       else:
#         right_node = node_stack.pop()
#         left_node = node_stack.pop()
#         node = Node( is_numeric=False, val = c, left=left_node, right=right_node)

#       node_stack.append(node)
#     return node_stack[0]


  

def subArrayRange(arr):
  dp = [[(0,0) for _ in range(len(arr))] for _ in range(len(arr)) ]
  summ = 0 
  for i in range(len(arr)):
    for j in range(i,len(arr)):
      if j == i:
        dp[i][j] = (arr[i], arr[j])
      else:
        first, second = dp[i][j-1]
        if arr[j] < dp[i][j-1][0]:
          first = arr[j]
        if arr[j] > dp[i][j-1][1]:
          second = arr[j]
        dp[i][j] = (first, second)
        summ += second - first
  print(dp)
  print(summ)
  return summ


subArrayRange([4,-2,-3,4,1])


def find_pos(target, arr):
  l = 0 
  r = len(arr)-1 
  if target < arr[0]:
    return -1 
  if target >= arr[r]:
    return r
  while l+1 < r:
    mid = (l+r)//2
    if arr[mid] == target:
      while arr[mid]==target:
        mid=mid+1
      return mid-1
    if arr[mid] < target:
      l=mid
    else:
      r=mid
  print(l,r)
  return l

def findMedian(nums1, nums2):
  median = -1
  if len(nums1) <= len(nums2):
    shorter, longer= nums1, nums2
  else:
    shorter, longer = nums2, nums1 
  
  for i in shorter:
    j = find_pos(i, longer)
    if j == -1:
      longer = [i]+longer
    elif j == len(longer) and i >= longer[j]:
      longer.append(i)
    else:
      longer= longer[:j+1] + [i] + longer[j+1:]
  
  print(longer)
  l = len(longer)
  mid = l//2 
  if l%2 == 0: 
    median = (float)(longer[mid] + longer[mid-1]) / 2
  else:
    median = longer[mid]

  return median

print(findMedian([0], [0,1,1]))
import string

print(string.ascii_lowercase)


beginWord = "hit"
endWord = "cog"
wordList = ["hot","dot","dog","lot","log","cog"]
def word_ladder(beginword, endword, wordlist):
  q = deque()
  q.append((beginword, 1))
  visited = set()
  wordlist = set(wordlist)
  # ls = string.ascii_lowercase
  
  def oneDiff(word1, word2):
    if len(word1) != len(word2) or word1 == word2:
      return False
    for i in range(len(word1)):
      temp1=word1[:i]+'*'+word1[i+1:]
      temp2=word2[:i]+'*'+word2[i+1:]
      if temp1==temp2:
        return True
    return False

  if endword not in wordlist:
    return 0
  while q:
    word, length = q.popleft()
    if word == endWord:
      return length
    for s in wordlist:
      if s not in visited and oneDiff(s, word):
        visited.add(s)
        q.append((s,length+1))
  return 0 


print(word_ladder(beginWord, endWord, wordList))

class TrieNode(object):
  def __init__(self):
    self.children = defaultdict(TrieNode)
    self.is_end = False

def createTrie(words):
  root = TrieNode()
  for word in words:
    curr = root
    for letter in word:
      if letter not in curr.children:
        curr.children[letter] = TrieNode()
      curr=curr.children[letter]
    curr.is_end = True
  return root

#               m 
#             o
#           u    n
#         s         i
#       e (end)       t
#     p                 o
#   a                      r (end)
# d (end)

def searchSuggestion(word, root):
  #mo 
  def dfs(node, curr_word, wordlist):
    if node.is_end:
      wordlist.append(curr_word)
    for k in node.children:
      dfs(node.children[k], curr_word+k, wordlist)

  wordlist = [] 
  curr = root
  i=0
  while i < len(word):
    if word[i] not in curr.children:
      return wordlist
    else:
      curr=curr.children[word[i]]
      i+=1
  dfs(curr, word, wordlist)
    
  return wordlist

words = ["oath","pea","eat","rain"]
board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
def wordSearch2(board, words):
  root = createTrie(words)
  rows = len(board)
  cols = len(board[0])
  result = []
  dr = [1,-1,0,0]
  dc = [0,0,-1,1]
  
  def back_track(r,c, curr_word):
    wordlist = searchSuggestion(curr_word, root)
    if not len(wordlist):
      return 
    print(wordlist)
    if curr_word in wordlist:
      result.append(curr_word)
    for i in range(4):
      rr = r+dr[i]
      cc = c+dc[i]
      if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
        continue
      back_track(rr,cc, curr_word+board[rr][cc])


  for r in range(rows):
    for c in range(cols):
      letter = board[r][c]
      if letter in root.children:
        back_track(r,c, letter)
          



  # def bfs_board(sr,sc):
  #   q = deque()
  #   q.append( (sr,sc, board[sr][sc]) )
  #   dr = [1,-1,0,0]
  #   dc = [0,0,-1,1]
  #   curr_word = ""
  #   result = []
  #   visited = [[0 for _ in range(cols)] for _ in range(rows)] 
    
  #   def explore_neighbor(r, c):
  #     for i in range(4):
  #       rr = r + dr[i]
  #       cc = c + dc[i]
  #       if rr < 0 or cc < 0 or rr >= rows or cc >= cols or visited[rr][cc]:
  #         continue
  #       visited[rr][cc] = True
  #       q.append( (rr, cc, board[rr][cc]) )

  #   while len(q):
  #     l = len(q)
  #     curr_level = []
  #     for i in range(l):
  #       r,c, letter = q.popleft()
  #       curr_level.append(letter)
  #       explore_neighbor(r, c)
  #     print(curr_level)

  # bfs_board(0,0)
  print(result)
  print("Hi")


wordSearch2(board, words)



def maxSlidingWindow(nums, k):
  L = len(nums)
  if k > L:
    return [max(nums)]
  start = 0
  end = k-1
  result = []
  max_idx = -1
  def get_max_idx(arr, idx):
    curr_max = float("-inf")
    temp_max_idx = 0
    for i in range(len(arr)):
      if arr[i]>= curr_max:
        curr_max = arr[i]
        temp_max_idx = i
    return (temp_max_idx + idx)
      
  while end < L:
    if max_idx < start:
      max_idx = get_max_idx(nums[start:start+k], start)
    elif nums[end] > nums[max_idx]:
      max_idx = end
    result.append(nums[max_idx])
    start+=1 
    end+=1
  return result
print(maxSlidingWindow([1,3,-1,-3,5,3,6,7], 3))
print(maxSlidingWindow([12,3,4,5], 7))


class MedianFinder(object):
  def __init__(self):
    self.M = []  # maxheap 
    self.m = []  # minheap
    heapq.heapify(self.M)
    heapq.heapify(self.m)
  
  def addNum(self, num):
    heapq.heappush(self.M, -1*num)
    j =  heapq.heappop(self.M)*-1
    heapq.heappush(self.m, j)
    if len(self.m) > len(self.M):
      k = heapq.heappop(self.m)*-1
      heapq.heappush(self.M, k)
    print(f'Maxheap =  {self.M}')
    print(f'Minheap = {self.m}')

  def findMedian(self):
    if len(self.M) == len(self.m):
      return ( (self.M[0]*-1) + (self.m[0]) )*0.5
    else:
      return self.M[0]*-1

arr = [41, 35, 62, 5, 97, 108]
med = MedianFinder()
for i in arr:
  med.addNum(i)
  print(f'Median = {med.findMedian()}')


class TreeNode(object):
  def __init__(self, val):
    self.val = val
    self.left = None 
    self.right = None

def createBinaryTree(i, arr, node, n,):
  if i < n and arr[i] != None:
    node = TreeNode(arr[i])
    node.left =  createBinaryTree( 2*i+1, arr, node.left, n )
    node.right = createBinaryTree( 2*i+2, arr, node.right, n)
  return node

arr = [1,2,3,4,5,6,7,8,9]
i = 0 

root = createBinaryTree(i, arr, root, len(arr))

def levelOrderTraversal2(root):
  if not root:
    return None 
  q = deque()
  q.append(root)
  while q:
    l = len(q)
    p = []
    for i in range(l):
      node = q.popleft()
      p.append(node.val)
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
    print(p)
    print("\n")
  
def printLeftAndRightSubtreesAtEachNode(root):
    if not root:
        return []
    
    leftTree = printLeftAndRightSubtreesAtEachNode(root.left)
    rightTree = printLeftAndRightSubtreesAtEachNode(root.right)
    print(root.val, leftTree, rightTree)
    return [root.val] + leftTree+ rightTree



print("\nLevelOrderTravsersal ===============")
levelOrderTraversal2(root)

print("\ninOrderTravsersal ===============")
def inOrderTraversal(root):
  if not root:
    return 
  inOrderTraversal(root.left)
  print(root.val, end = " ")
  inOrderTraversal(root.right)

inOrderTraversal(root)

print("\nPreorderTravsersal ===============")
def preOrderTraversal(root):
  if not root:
    return 
  print(root.val, end=" ")
  preOrderTraversal(root.left)
  preOrderTraversal(root.right)

preOrderTraversal(root)

print("\nPostorderTravsersal ===============")
def postOrderTravsersal(root):
  if not root:
    return 
  postOrderTravsersal(root.left)
  postOrderTravsersal(root.right)
  print(root.val, end=" ")
  # ltree = printLeftAndRightSubtreesAtEachNode(root.left)
  # rtree = printLeftAndRightSubtreesAtEachNode(root.right)
  # print([root.val], ltree , rtree)

postOrderTravsersal(root)
print("\n----------------------------------------")

printLeftAndRightSubtreesAtEachNode(root)
def height_of_tree(root):
  if not root:
    return 0 
  return max(height_of_tree(root.left), height_of_tree(root.right))+1

print(height_of_tree(root))


def all_paths_of_tree(root):
  paths = [] 
  if not root:
    return paths

  def dfs(node, curr_path, paths):
    if not node:
      return
    if node.left == None and node.right == None:
      paths.append(curr_path)
      return
    if node.left:
      dfs(node.left, curr_path+[node.left.val], paths)
    if node.right:
      dfs(node.right, curr_path+[node.right.val], paths)

  dfs(root, [root.val], paths)
  return paths 

print(all_paths_of_tree(root))


def wordBreak(s, wordDict):
  def helper(s, wordDict, memo):
    if len(s) == 0:
      return True
    if s in memo:
      return memo[s]
    for word in wordDict:
      if len(word) <= len(s) and word == s[0:len(word)] and helper(s[len(word):], wordDict, memo):
        memo[s]=True
        return True
    memo[s] = False
    return False
  
  memo = defaultdict(bool)
  return helper(s, wordDict, memo)

def findAllConcatenatedWordsInADict(words):
  wordDict = defaultdict()
  result = []
  for word in words:
    wordDict[word] = True
  
  for s in words: 
    wordDict.pop(s)
    if wordBreak(s, wordDict):
      result.append(s)
    wordDict[s] = True
  return result
    

words = ["cat","cats","catsdogcats","dog","dogcatsdog","hippopotamuses","rat","ratcatdogcat"]
print(findAllConcatenatedWordsInADict(words))

class TrieNode(object):
  def __init__(self):
    self.children = defaultdict(TrieNode)
    self.is_end = False

def makeTrie(words):
  root = Trie()
  for word in words:
    curr = root
    for letter in word:
      if letter not in curr.children:
        curr.children[letter] = TrieNode()
      curr = curr.children[letter]
    curr.is_end = True  
  return root




def traverseTrie(root:TrieNode):
  curr = root
  result = []

  def dfs(node:TrieNode, word_so_far):
    if node.is_end:
      result.append(word_so_far)
    if not(len(node.children)):
      return
    else:
      for j in node.children:
        dfs(node.children[j], word_so_far+j)

  dfs(curr, "")
  print(result)

def searchWordInTrie(root, word):
  
  def dfs(curr, word_so_far, word):
    if curr.is_end:
      if word_so_far == word:
        return True
    if not(len(curr.children)):
      return False
    for j in curr.children:
      if dfs(curr.children[j], word_so_far+j, word):
        return True
    return False

  return dfs(root, "", word)

def findAllConcatenatedWords(words):
  root = makeTrie(words)
  result = []
  def helper(root, word, memo):
    if not len(word):
      return True
    if word in memo:
      return memo[word]
    for j in range(len(word)):
      left = word[:j]
      right = word[j:]
      if len(left) and len(right):
        if searchWordInTrie(root, left) and helper(root, right, memo):
          memo[word] = True
          return True
      memo[word]=False

  memo = defaultdict(bool)
  for word in words:
    if not len(word):
      continue
    for i in range(1,len(word)):
      left = word[:i]
      right = word[i:]
      if len(left) and len(right):
        if left in memo and memo[left] == False:
          continue
        if right in memo and memo[right] == False:
          continue
        if searchWordInTrie(root, left) and helper(root, right, memo):
          result.append(word)
          memo[left] = True
          memo[right] = True
        
  return result 

root = makeTrie(words)
traverseTrie(root)
print(searchWordInTrie(root, "catsdogcats"))
print(searchWordInTrie(root, "catsd"))
print(findAllConcatenatedWords(words))


from collections import defaultdict


def solution(A, B):
    # write your code in Python 3.6
    strA = str(A)
    strB = str(B)

    # print(strA, strB)
    if len(strA)>len(strB):
        return -1 
    l = 0 
    r = len(strA)
    for l in range(len(strB)-len(strA)+1):
        if strB[l:r] == strA:
            return l
        r+=1
    return -1


solution(53, 1978653)


import math

def something(A):
  tempA = A 
  while tempA >=0:
    n = tempA//2
    if n*n+1<=tempA:
      break
    tempA = tempA//2
  while n*(n+1) <= A:
    n+=1
  print(n)

something(21)

def solution(A, B):
    # write your code in Python 3.6
    # lets binary search and find the lower multiple 
    # which can result to A 
    # for e.g if A is 100 divide by 2 and we get 50 
    
    left_boundary = int(math.sqrt(A))
    if left_boundary*left_boundary+1 < A:
        left_boundary+=1 
    print(left_boundary)

    right_boundary = int(math.sqrt(B))
    if right_boundary*(right_boundary+1) > B:
        right_boundary-=1
    m = right_boundary+1 

    print(m - left_boundary)
    return m-left_boundary
print(solution(21, 29))


# Given: A sorted array A of size N
# Task: Delete all duplicate elements from A
nums = [1,1,1,1,1,1,3,3,3,3,3,4,4,4,4,4,5,5,5,5,6,7,8,9]
nums = [1,2]
def deleteDuplicates(nums):
  l = 0 
  for r in range(1, len(nums)):
    if nums[l] != nums[r]:
      l=l+1
      nums[l] = nums[r]
  return nums[0:l+1]

print(deleteDuplicates(nums))


# 8.
# Given: An unsorted array arr[] of n positive integers
# Task: Find the number of triangles that can be formed with three different 
# arrays elements if the elements were lengths of the three sides of the triangle. 

def CountTriangles(nums):
  count = 0
  nums = sorted(nums)
  for i in range(0, len(nums)-2):
    k = i+1 
    for j in range(i+1, len(nums)-1):
      while k < len(nums) and nums[i]+nums[j] > nums[k]:
        k+=1
      if k > j:
        count += k-j-1 
  return count


# 9.
# Given: An array A of positive integers
# Task: Find the leaders in the array (an element is a leader 
# if it is greater than or equal to all the elements to its right) 

nums = [5,4,10,2,8,3,9,2]
def findLeader(nums):
  max_so_far = float("-inf")
  result = []
  for i in range(len(nums)-1, -1, -1):
    if nums[i]>max_so_far:
      result.append(i)
      max_so_far = nums[i]
  return result  

print(findLeader(nums))

# 10.
# Given: An array A of N elements
# Task: Find minimum index-based distance between two elements, x and y

def minimumDistance(nums, x, y):
  
  prevXidx = -1 
  prevYidx = -1 
  minDist = float("inf")
  
  for idx, val  in enumerate(nums):
    if val == x:
      prevXidx = idx
    if val == y:
      prevYidx = idx
    if prevYidx != -1 and prevXidx != -1:
      minDist = min(minDist, abs(prevYidx-prevXidx), abs(prevXidx-prevYidx))
  
  return minDist

# 11
# Given: An array A of N integers
# Task: Find any 3 elements in it such that A[i] < A[j] < A[k] and i < j < k


arr= [0, 1, 5, 2, 4]
def increasingIndex(arr):
  left_smaller = [-1]*len(arr)
  right_greater = [-1]*len(arr)

  min_so_far = float("inf")
  idx = -1
  for i in range(len(arr)):
    if arr[i] < min_so_far:
      min_so_far = arr[i]
      left_smaller[i] = i
      idx = i
    else:
      left_smaller[i] = idx
  
  max_so_far = float("-inf")
  idx = -1
  for i in range(len(arr)-1, -1, -1):
    if arr[i] > max_so_far:
      max_so_far = arr[i]
      right_greater[i] = i
      idx = i
    else:
      right_greater[i] = idx
  
  print(left_smaller)
  print(right_greater)

  for i in range(len(arr)):
    if left_smaller[i] != i and right_greater[i] != i:
      return (left_smaller[i], i, right_greater[i])

  return (-1,-1,-1)

print(increasingIndex(arr))


# 12
# Given: An array A of N elements
# Task: Find the majority element in the array (a majority element 
# in an array A of size N is an element that appears more than N/2 times in the array)

def majorityElement(arr):
  d = defaultdict(int)
  for i in range(len(arr)):
    d[arr[i]]+=1 
    if d[arr[i]] >= (len(arr)//2)+1:
      return arr[i]
  return None 


# 13
# Given: A sorted array arr[] of distinct integers
# Task: Sort the array into a wave-like array and 
# return it — arrange the elements into a sequence such that a1 >= a2 <= a3 >= a4 <= a5 ...


def zigzagSort(arr):
  arr = sorted(arr)
  n = len(arr)
  left_arr = sorted(arr[:n//2], reverse=True)
  right_arr = arr[n//2:]
  result = []
  while len(left_arr) and len(right_arr):
    result.append(right_arr.pop())
    result.append(left_arr.pop())
  if len(right_arr):
    result.append(right_arr.pop())
  if len(left_arr):
    result.append(left_arr.pop())
  print(result)


zigzagSort([1,2,3,4,5,6])


words = ['geeksforgeeks', 'geeks', 'geezer', 'gee']

def commonPrefixUtil(str1, str2):
  min_length = min(len(str1), len(str2))
  prefix = []
  for i in range(min_length):
    if str1[i] == str2[i]:
      prefix.append(str1[i])
    else:
      break
  
  return "".join(prefix)

def commonPrefix(words, n):
  prefix = words[0]
  for i in range(1,n):
    prefix = commonPrefixUtil(prefix, words[i])
  return prefix

def longestCommonPrefix(words):
  
  n = len(words)
  result = commonPrefix(words, n)
  print("CommonPrefix is :", result)

longestCommonPrefix(words)

#  14. Max j-i 
def  maxDistance(nums):
  n = len(nums)
  maxFromRight = [0]*n
  maxFromRight[n-1] = nums[n-1]
  for i in range(n-2, -1, -1):
    if nums[i] > maxFromRight[i+1]:
      maxFromRight[i] = nums[i]
    else:
      maxFromRight[i] = maxFromRight[i+1]

  maxdistance = 0
  for i in range(n):
    # Do binary search to find next greater element 
    l = i+1
    r = n
    ans = i
    while l <= r:
      m = (l+r)//2
      if nums[i] <= maxFromRight[m]:
        ans = max(ans, m)
        l = m+1 
      else:
        r = m-1
    maxdistance = max(maxdistance, ans-i)

  return maxdistance


#   Given: An array nums[] of size N
# Task: Construct a Product Array P (of same size N) such that P[i] is 
# equal to the product of all the elements of nums except nums[i]

#       [ 1, 3, 4, 5, 1, -3, -5]
# l->r[1, 1, 1, 3 ,12, 60, 0, 0 ]
# r->l[0  0, 0, 0 , 15,-5, 1, 1]
def productArray(nums):
  leftProduct =  [1]*len(nums)
  rightProduct = [1]*len(nums)
  
  for i in range(1,len(nums)):
    leftProduct[i] = leftProduct[i-1]*nums[i-1]
  for i in range(len(nums)-2, -1, -1):
    rightProduct[i] = rightProduct[i+1]*nums[i+1]
  
  print(leftProduct)
  print(rightProduct)
  
  result = []
  for i in range(len(nums)):
    result.append(leftProduct[i]*rightProduct[i])
  print(result)
  
  return result 

productArray([ 1, 3, 4, 5, 1, -3, -5])

# 16.
# Partition the array around the range such 
# that the array is divided into three parts:  
# All elements smaller than a come first; all elements 
# in range a to b come next; 
# all elements greater than b appear in the end

# assuming a < b
# ? are a and b in the array 
# deque -> 5,1,14,20,
# 3 stacks 1,3,2,4,5,1
#           20,20,14
#          54,87,98,32 
nums = [1, 14, 5, 20, 4, 2, 54, 20, 87, 98, 3, 1, 32]
                          #  s                                       
                          #             e
                          #             i
lowVal = 14
highVal = 20
# result = [1, 5, 4, 2, 1, 3, 14, 20, 20, 98, 87, 32, 54]
def threeWayPartition(arr, n, lowVal, highVal):
  start = 0
  end = n - 1
  i = 0
  while i <= end:
    if arr[i] < lowVal:
      arr[i], arr[start] = arr[start], arr[i]
      i += 1
      start += 1
    elif arr[i] > highVal:
      arr[i], arr[end] = arr[end], arr[i]
      end -= 1
    else:
      i += 1
  print(arr)

threeWayPartition(nums, len(nums), lowVal, highVal)


# 17. Easy 
# Given: An array A of size N 
# (the elements of the array are distinct and are sorted)
# Task: Find all pairs in the array that add-up to a number K 

# 18.
# Given: An array arr[] of N non-negative integers representing the height of blocks
# Task: If the width of each block is 1, write a code to calculate how much water can be trapped 
# between the blocks during the rainy season

nums = [3,1,0,5,2,4,7]
def trappingRainWater(nums):
  leftMax =  [0]*len(nums)
  rightMax = [0]*len(nums)
  leftMax[0] = nums[0]
  rightMax[-1] = nums[-1]
  for i in range(1,len(nums)):
    leftMax[i] = max(leftMax[i-1], nums[i])
  for i in range(len(nums)-2, -1, -1):
    rightMax[i] = max(rightMax[i+1], nums[i])
  totalWater = 0
  for i in range(len(nums)):
    diff = min(leftMax[i], rightMax[i])
    totalWater = totalWater+(diff - nums[i])
  return totalWater

print(trappingRainWater(nums))

# 19.
# Given: An array of integers
# Task: Find the inversion count in the array 
# (the inversion count determines how far away the array is from being sorted) 

def findInversions(nums):

  h= []
  heapq.heapify(h)
  h.append(nums[0])
  count = 0
  for i in nums[1:]:
    while len(h) and i > h[0]:
      heapq.heappop(h)
    count += len(h)
    heapq.heappush(h, i)
  print(count)

nums =  [1, 9, 6, 4, 5]
findInversions(nums)


def find_repeat_index(word):
  partitions = []
  previous_split = 0
  for i in range(1,len(word)):
    if word[i-1]!=word[i]:
      partitions.append(word[previous_split:i])
      previous_split = i
  partitions.append(word[previous_split:])
  print(partitions)

  max_length = 0 
  for partition in partitions:
    if len(partition) > max_length:
      max_length= len(partition)
  if max_length < 3:
    return -1 
  
  mod1_index = -1 
  mod2_index = -1 
  index = 0 
  for partition in partitions:
    length = len(partition)
    if length < 3:
      index += length
    if length % 3 == 0:
      return index 
    if length % 3 == 1 and mod1_index == -1:
      mod1_index = index 
    if length % 3 == 2 and mod2_index == -1:
      mod2_index = index 
    index+=length

  if mod1_index > -1:
    return mod1_index 
  if mod2_index > -1:
    return mod2_index
  return 0 

print(find_repeat_index("bbaaaaa"))



def passwordChecker(word):

  def find_repeating_index(word):
    pass

  def has_lower_upper_digit(word):
    has_upper = any(l.isupper() for l in word) 
    has_lower = any(l.islower() for l in word) 
    has_digit = any(l.isdigit() for l in word)
    return (has_upper and has_lower and has_digit)


  def is_strong_password(word):
    if len(word) < 6:
      return False 
    if len(word) > 20:
      return False
    if find_repeating_index(word):
      return False
    if not has_lower_upper_digit(word):
      return False
    return True
    


def checkPalindrome(s):
  return s == s[::-1]

def findClosestPalindrome(s):
  l = 0 
  r = len(s)-1
  result = None
  dist = float("inf")
  diff = 0
  new_s= s
  while l <= r:
    if s[l] != s[r]: 
      new_s = new_s[:r]+s[l]+new_s[r+1:]
      if checkPalindrome(new_s):
        diff = abs(int(s)-int(new_s))
        if diff < dist:
          dist = diff
          result = new_s
    l+=1 
    r-=1 
  return s if not result else result

findClosestPalindrome("1234")

print([findClosestPalindrome(s) for s in ["123","1234", "999","1000"]])
 


def verticalSumBinaryTree(root):
   
  result = []
  level_dict = defaultdict(int)
  if not root:
    return []

  def preOrderTraversal(node, level_dict, level):
    if not node:
      return 
    level_dict[level]+=node.val
    preOrderTraversal(node.left, level_dict, level-1)
    preOrderTraversal(node.right, level_dict, level+1)


  preOrderTraversal(root, level_dict, 0)

  for key in sorted(level_dict.keys()):
    result.append(level_dict[key])
  return result

arr = [1,2,3,4,5,6,7]
i = 0 
root = createBinaryTree(i, arr, root, len(arr))

print(verticalSumBinaryTree(root))


def sumOfAllLeafNodes(root):
  if not root:
    return 0 

  def dfs(node, summ):
    if not node:
      return 0
    if node.left == None and node.right == None:
      # print(summ+node.val, end = " ")
      return summ+node.val
    return dfs(node.left, summ) + dfs(node.right, summ)

  summ = dfs(root, 0)
  return summ 


arr = [1,2,3,4,5,6,7]
i = 0 
root = createBinaryTree(i, arr, root, len(arr))
print(sumOfAllLeafNodes(root))



def sumOfLeafAtLowestLevel(root):
  if not root:
    return 0 
  result = 0 

  lowest_level = float("inf")
  d = deque()
  d.append(root)
  current_level = 0
  while len(d):
    l = len(d)
    if current_level > lowest_level:
        break 
    for _ in range(l):
      node = d.popleft()
      if node.left == None and node.right == None:
        result += node.val
        lowest_level = current_level
        continue
      if node.left:
        d.append(node.left)
      if node.right:
        d.append(node.right)
    current_level += 1 


  return result

arr = [1,2,3,4,5,6,7, None, None, 8, None, None, 9]
i = 0 
root = createBinaryTree(i, arr, root, len(arr))
print(levelOrderTraversal(root))
print(sumOfLeafAtLowestLevel(root))

def isIdentical(root1, root2):
  
  def isIdenticalHelper(node1, node2):
    if not node1 and not node2:
      return True
    if (node1 and not node2) or (node2 and not node1) or ( node1.val != node2.val ):
      return False
    return isIdenticalHelper(node1.left, node2.left) and isIdenticalHelper(node1.right, node2.right)

  return isIdenticalHelper(root1, root2)

arr1 = [1,2,3,4,5,6]
arr2 = [1,2,3,4,5,6]
root1 = None 
root2 = None 
i = 0 
root1 = createBinaryTree(i, arr, root1, len(arr))
i = 0 
root2 = createBinaryTree(i, arr, root2, len(arr))
print(isIdentical(root1, root2))


def mirror(root):
  if not root:
    return None 
  def preOrderTraversal(node):
    if not node:
      return 
    node.left, node.right = node.right, node.left
    preOrderTraversal(node.left)
    preOrderTraversal(node.right)
  preOrderTraversal(root)
  return root
arr = [1,2,3,4,5,6]
i = 0 
root1 = createBinaryTree(i, arr, root1, len(arr))
levelOrderTraversal(root1)
root = mirror(root1)
levelOrderTraversal(root)


def symmetricTrees(root):

  def isSymmetricHelper(node1, node2):
    if (not node1 and not node2):
      return True
    if (node1 and not node2) or (node2 and not node1) or (node1.val != node2.val):
      return False
    return isSymmetricHelper(node1.left, node2.right) and isSymmetricHelper(node1.right, node2.left)

  return isSymmetricHelper(root.left, root.right)

arr = [1,2,3,4,5,5,4]
i = 0 
root = createBinaryTree(i, arr, root, len(arr))
print(symmetricTrees(root))


def diameterOfTree(root):
  if not root:
    return 

  maxDiameter = [0]
  def heightOfTree(root):
    if not root:
      return 0 
    return 1+max(heightOfTree(root.left), heightOfTree(root.right))

  def postOrderTraversal(root, memo):
    if not root:
      return 
    postOrderTraversal(root.left, memo)
    postOrderTraversal(root.right, memo)
    if root.left in memo:
      leftTreeheight = memo[root.left]
    else:
      leftTreeheight = heightOfTree(root.left)
      memo[root.left] = leftTreeheight
    if root.right in memo:
      rightTreeheight = memo[root.right]
    else:
      rightTreeheight = heightOfTree(root.right)
      memo[root.right] = rightTreeheight

    leftPart = 1+leftTreeheight
    rightPart = 1+rightTreeheight

    diameter = max( leftPart, rightPart, 1+leftTreeheight+rightTreeheight)
    maxDiameter[0] = max(diameter, maxDiameter[0])

  postOrderTraversal(root, {})
  return maxDiameter[0]

arr  = [10, 20, 30, 40, 50]
i = 0 
root = createBinaryTree(i, arr, root, len(arr))
print(diameterOfTree(root))

        #       10 
        #    20     30
        # 40     50   

def isSumProperty(root):
  if not root:
    return True
  if root.left is None and root.right is None:
    return True
  l = True
  r = True
  lvalue = 0 
  rvalue = 0
  if root.left:
    l = isSumProperty(root.left)
    lvalue = root.left.data
  if root.right:
    r = isSumProperty(root.right)
    rvalue = root.right.data
  
  return (l and r and root.data == lvalue+rvalue )


def isBST(root):
  if not root:
    return True

  left_boundary = float("-inf")
  right_boundary = float("inf")

  def inOrderTraversal(node, left_boundary, right_boundary):
    if not node:
      return True
    
    l = inOrderTraversal(node.left, left_boundary, node.val)
    r = inOrderTraversal(node.right, node.val, right_boundary)
    print(l, r, node.val, left_boundary, right_boundary)
    return ( l and r and left_boundary < node.val < right_boundary)
    
  return inOrderTraversal(root, left_boundary, right_boundary)


def sortedArrayToBST(arr):
  
  if not len(arr):
    return None
  else:
    if len(arr) % 2:
      m = len(arr)//2
    else:
      m = len(arr)//2-1
    root = Node(arr[m])
    root.left = sortedArrayToBST(arr[:m])
    root.right = sortedArrayToBST(arr[m+1:])
    return root


def largestValues(root):
  result = []
  if not root:
    return result
  d = deque()
  d.append(root)
  while len(d):
    l = len(d)
    currmax = float("-inf")
    for _ in range(l):
      node = d.popleft()
      currmax = max(currmax, node.val)
      if node.left:
        d.append(node.left)
      if node.right:
        d.append(node.right)
    result.append(currmax)
  return result
  

# class Node:
#     def __init__(self, val, k):
#         self.right = None
#         self.data = val
#         self.left = None
#         self.key = k


class Solution:
  def inorderSuccessor(self, root, x):
    result = []
    previousVisitedNode = [None]
    def inOrderTraversal(node, prev, x):
      if not node:
        return 
      inOrderTraversal(node.left, node, x)
      print(f"node {node.val}")
      if previousVisitedNode[0] == x:
        result.append(node.val)
      previousVisitedNode.pop()
      previousVisitedNode.append(node.val)      
      inOrderTraversal(node.right, node, x)
    
    inOrderTraversal(root, None, x)
    return result


def KthLargestElement(root, k):
  print("--------------------------------")
  result = [0]
  count = [k]
  def postOrderTraversal(node):
    if not node:
      return 
    postOrderTraversal(node.right)
    if count[0] == 1:
      result[0] = node.val
    print(node.val)
    count[0]-=1
    postOrderTraversal(node.left)

  postOrderTraversal(root)
  print(result[0])



def maxSlidingWindow(nums, k):
  l = 0 
  r = l+k
  # total_max = float("-inf")
  curr_max = max(nums[l:r])
  result = [curr_max]
  while r < len(nums):
    if r < len(nums) and nums[r] >= curr_max: 
      curr_max = nums[r]
    elif nums[l] == curr_max: 
      curr_max = max(nums[l:r])
    result.append(curr_max)  
    l = l+1 
    r = r+1
  print(result)

maxSlidingWindow([1,3,-1,-3,5,3,6,7], k = 3)


def mergeSortedArrays(A, B):
  '''
  a = [0, 0, 0, 4, 5, 6]
    a       ip
  # b = [1,2,3 ]
             b
  # result = a = [1,1,2,3,5,7]
  '''
  ip = len(A)-1 
  a = len(A)-len(B)-1
  b = len(B)-1

  while a >= 0 and b >= 0:
    if A[a] > B[b]:
      A[ip] , A[a] = A[a], A[ip]
      a-=1 
    else:
      A[ip]  = B[b]
      b=b-1
    ip=ip-1

  while b>=0:
    A[ip] = B[b]
    b=b-1
    ip=ip-1
  
  print(A)

A = [2,4,6,0,0,0]
B = [1,3,7]

mergeSortedArrays(A, B)


def printVector(v, i):
    for j in range(i, len(v)):
        print(v[j], end=" ")
    print()

def something():
  k = 3 
  path = [1,-2,3,1]
  f = 0
  for j in range(len(path) - 1, -1, -1):
      f += path[j]

      # If path sum is k, print the path
      if (f == k):
          printVector(path, j)

something()


def diameterTree(root): 
  if not root: 
    return 

  maxD = [0]
  def postOrderTraversal(node):
    if not node:
      return 0 
    lh = postOrderTraversal(node.left)
    rh = postOrderTraversal(node.right)
    maxD[0] = max(maxD[0], 1+lh+rh)

    return 1+max(lh,rh)
  postOrderTraversal(root)

# sol = Solution()
# # arr  = [2,1,3]
# arr  = [20,8,22,4,12,None, None, None, None, 10,14]
# i = 0 
# root = createBinaryTree(i, arr, root, len(arr))
# # print(sol.inorderSuccessor(root, 2))
# KthLargestElement(root, 3)



# arr  = [20,8,22,4,12,None, None, None, None, 10,14]
# # i = 0 
# # root = createBinaryTree(i, arr, root, len(arr))
# root = sortedArrayToBST(arr)
# levelOrderTraversal(root)




