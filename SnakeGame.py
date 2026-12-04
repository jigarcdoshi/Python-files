from collections import deque, defaultdict 

class SnakeGame(object):
    
    def __init__(self, width, height, food):
        self.grid = [ ["0" for _ in range(width)] for _ in range(height) ]
        self.cols = width 
        self.rows = height
        self.food = food
        self.food_idx = 0
        self.q = deque()
        self.q.append((0,0))
        self.dict = defaultdict()
        self.dict[0,0] = True
        self.grid[0][0] = "S"
        self.score = 0
        print(self.grid)

    def check_within_grid_boundary(self, rr, cc):
        if rr < 0 or cc < 0 or rr >= self.rows or cc >= self.cols:
            return False 
        return True
    
    def bodyhit(self, rr, cc):
        return (rr,cc) in self.dict

    def newgrid(self, rr, cc):
        if self.check_within_grid_boundary(rr, cc) and not self.bodyhit(rr, cc):
            if self.grid[rr][cc] != "F":
                r,c = self.q.popleft()
                self.grid[r][c] = "0"
                self.dict.pop((r,c))
            else:
                self.food_idx += 1
                self.score += 1
            self.q.append((rr,cc))
            self.grid[rr][cc] = "S"
            self.dict[(rr,cc)] = True
            return self.score
        else:
            return -1
    

    def move(self, direction):
        if self.food_idx < len(self.food):
            r, c = self.food[self.food_idx] 
            self.grid[r][c] = 'F'
        print(self.grid)
        r,c = self.q[-1]
        if direction == "R":
            rr = r 
            cc = c+1

        if direction == "D":
            rr = r+1 
            cc = c
            
        if direction == "U":
            rr = r-1 
            cc = c
            
        if direction == "L":
            rr = r 
            cc = c-1
            
        val = self.newgrid(rr, cc)
        print(self.grid)
        return val


commands = ["SnakeGame","move","move","move","move","move","move","move","move","move","move","move","move"]
values = [ [3,3,[[2,0],[0,0],[0,2],[2,2]]], ["D"],["D"],["R"],["U"],["U"],["L"],["D"],["R"],["R"],["U"],["L"],["D"]]

for i, command in enumerate(commands):
    if command == "SnakeGame":
        obj = SnakeGame(values[i][0], values[i][1], values[i][2] )
    else:
        print(obj.move( values[i][0]) )


board = [["A","B","C","E"],
         ["S","F","C","S"],
         ["A","D","E","E"]], 
word = "ABCCED"
def wordSearch(board, word):
    rows = len(board)
    cols = len(board[0])
    
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]

    def explore_neighbors(r, c, visited, idx):
        # if r == rows-1 and c == cols -1:
        #     print(curr_path)
        #     return True
        if idx == len(word):
            return True
        for i in range(4):
            rr = r+dr[i]
            cc = c+dc[i]
            if rr < 0 or cc < 0 or rr >= rows or cc >= cols :
                continue
            if board[rr][cc] != word[idx] or visited[rr][cc]:
                continue
            if board[rr][cc] == word[idx]:
                visited[rr][cc] = 1
                if explore_neighbors(rr, cc, visited, idx+1): 
                    return True
                else:
                    visited[rr][cc] = 0 
            
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == word[0]:
                visited = [[0 for _ in range(cols)] for _ in range(rows)]
                visited[r][c] = 1
                if explore_neighbors(r,c, visited, 1):
                    return True
    return False    


maze = [
    ["+","+",".","+"],
    [".",".",".","+"],
    ["+","+","+","."]] 
 
entrance = [1,2]


def neareastExit(maze, entrance):
    rows = len(maze)
    cols = len(maze[0])
    sr, sc = entrance
    
    dr = [1,-1, 0,  0]
    dc = [0, 0, -1, 1]

    visited = [[0 for _ in range(cols)] for _ in range(rows) ]

    rq = deque()
    cq = deque()
    move_count = 0 
    nodes_left_in_current_layer = 1 
    nodes_in_next_layer = [0] 
    reached_end = False 
    rq.append(sr)
    cq.append(sc)
    visited[sr][sc] = True

    def explore_neighbor(r,c):
        for i in range(4):
            rr = r + dr[i]
            cc = c + dc[i]
            if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
                continue
            if visited[rr][cc] or maze[rr][cc] == "+":
                continue
            if maze[rr][cc] == ".":
                rq.append(rr)
                cq.append(cc)
                visited[rr][cc] = 1
                nodes_in_next_layer[0] += 1
    

    while len(rq):
        r = rq.popleft()
        c = cq.popleft()
        
        if (r == 0 or r == rows-1 or c == 0 or c == cols-1):
            if not( r == sr and c == sc):
                reached_end = True
                break
        explore_neighbor(r,c)
        nodes_left_in_current_layer -= 1
        if nodes_left_in_current_layer == 0: 
            nodes_left_in_current_layer = nodes_in_next_layer[0]
            nodes_in_next_layer[0] = 0
            move_count += 1 
        
    if reached_end: 
        return move_count
    else:
        return -1
        
maze = [["+","+","+"],[".",".","."],["+","+","+"]]
entrance = [1,0]
print(neareastExit(maze, entrance))


board = [
[-1,-1,-1,-1,-1,-1],
[-1,-1,-1,-1,-1,-1],
[-1,-1,-1,-1,-1,-1],
[-1,35,-1,-1,13,-1],
[-1,-1,-1,-1,-1,-1],
[-1,15,-1,-1,-1,-1]
]

import math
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


def spiralMatrix(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    visited = [[0 for _ in range(cols)] for _ in range(rows)]
    r = 0
    c = 0
    count_visited = 0

    result = []

    def move_right(r, c, result):
        count = 0
        while move(r, c, result):
            c=c+1
            count+=1 
        return count, r, c

    def move_down(r, c, result):
        count = 0
        while move(r, c, result):
            r=r+1
            count+=1 
        return count, r, c

    def move_left(r, c, result):
        count = 0
        while move(r, c, result):
            c=c-1
            count+=1 
        return count, r, c

    def move_up(r, c, result):
        count = 0
        while move(r, c, result):
            r = r-1
            count+=1 
        return count, r, c

    def move(rr, cc, result):
        if rr < 0 or cc < 0  or rr >= rows or cc >= cols or visited[rr][cc]:
            return False
        else:
            visited[rr][cc] = 1
            result.append(matrix[rr][cc])
            return True

    while count_visited < rows*cols:
        seen, r, c = move_right(r,c, result)
        count_visited += seen
        
        r=r+1
        c=c-1
        seen, r, c = move_down(r,c, result)
        count_visited += seen
        
        r=r-1
        c=c-1
        seen, r, c = move_left(r,c, result)
        count_visited += seen
        
        r=r-1
        c=c+1
        seen, r, c = move_up(r,c, result)
        count_visited += seen
        
        r=r+1
        c=c+1
    return result

matrix = [[1,2,3],[4,5,6],[7,8,9]]

print(spiralMatrix(matrix))


def transpose(matrix):
    new_matrix = []
    rows = len(matrix)
    cols = len(matrix[0])
    new_matrix = [[matrix[r][c] for r in range(rows) ] for c in range(cols)]
    new_matrix = new_matrix[::-1]
    return new_matrix


def spiralMatrix2(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    result = []
    while len(matrix):
        line = matrix[0]
        for i in line:
            result.append(i)
        matrix = matrix[1:]
        if len(matrix):
            matrix = transpose(matrix)

    print(result)

spiralMatrix2(matrix)



def shortestPathBinaryMatrix(grid):
    rows = len(grid)
    cols = len(grid[0])

    visited = [[0 for _ in range(cols)] for _ in range(rows)]

    rq = deque()
    cq = deque()

    move_count = 0 
    nodes_in_current_layer = 1 
    nodes_in_next_layer = [0] 

    rq.append(0)
    cq.append(0)
    visited[0][0] = 1
    reached_end = False

    dr = [1, -1, 0, 0, -1  -1, 1, 1]
    dc = [0, 0, -1, 1, -1, 1, -1, 1]

    def explore_neighbor(r,c):
        for i in range(len(dr)):
            # explore_directions
            rr = r+dr[i]
            cc = c+dc[i]
            
            # check boundaries
            if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
                continue
            # check if visited or blocked cell    
            if visited[rr][cc] or grid[rr][cc]:
                continue
            # visit current cell and add it to queue to explore its neighbors
            visited[rr][cc] = 1
            rq.append(rr)
            cq.append(cc)
            nodes_in_next_layer[0] += 1

    while len(rq):
        r = rq.popleft()
        c = cq.popleft()
        if r == rows-1 and c == cols-1:
            reached_end = True
            break
        explore_neighbor(r,c)
        nodes_in_current_layer -= 1
        if nodes_in_current_layer == 0:
            nodes_in_current_layer = nodes_in_next_layer[0]
            nodes_in_next_layer = [0]
            move_count += 1
    
    if reached_end:
        return move_count+1
    else:
        return -1


def something(grid):
    rows = len(grid)
    cols = len(grid[0])

    visited = [[0 for c in range(cols)] for r in range(rows)]
    rq = deque()
    cq = deque()
    if grid[0][0] != 0:
        return -1
    rq.append(0)
    cq.append(0)

    visited[0][0] = True
    nodes_left_in_current_layer = 1
    nodes_left_in_next_layer = [0] 
    move_count = 0 
    reached_end = False 
    
    dr = [1, -1, 0, 0, 1, -1, 1, -1]
    dc = [0, 0, -1, 1, 1, -1, -1, 1]

    def explore_neighbors(r, c, rows, cols):
        for i in range(len(dr)):
            rr = r+dr[i]
            cc = c+dc[i]

            if rr < 0 or cc < 0:
                continue
            if rr >= rows or cc >= cols:
                continue 
            if visited[rr][cc] or grid[rr][cc]:
                continue
            rq.append(rr)
            cq.append(cc)
            visited[rr][cc] = 1 
            nodes_left_in_next_layer[0] += 1

    while rq:
        r = rq.popleft()
        c = cq.popleft()
        if r == rows-1 and c == cols-1:
            reached_end = True
            break
        explore_neighbors(r,c, rows, cols)
        nodes_left_in_current_layer -= 1
        if nodes_left_in_current_layer == 0:
            nodes_left_in_current_layer = nodes_left_in_next_layer[0]
            nodes_left_in_next_layer = [0]
            move_count += 1      

    if reached_end:
        return move_count+1
    else:
        return -1

# grid = [[1,0,0],[1,1,0],[1,1,0]]
# print(shortestPathBinaryMatrix(grid))


def updateMatrix(grid):
    rows = len(grid)
    cols = len(grid[0])

    q = deque()
    dist = [[0  for _ in range(cols)] for _ in range(rows)]
    visited = [[0  for _ in range(cols)] for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 0:
                q.append((r,c))
                visited[r][c] = 1

    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1] 
    distance = 0
    while len(q):
        l = len(q)
        for _ in range(l):
            r, c = q.popleft()
            if grid[r][c] == 1:
                dist[r][c] = distance
            for i in range(4):
                rr = r+dr[i]
                cc = c+dc[i]
                if rr < 0 or cc < 0 or rr >= rows or cc >= cols or visited[rr][cc]:
                    continue 
                visited[rr][cc] = 1 
                q.append((rr,cc))
        distance+=1 
    return dist

grid = [[0,0,0],[0,1,0],[1,1,1]]
print(updateMatrix(grid))

import functools
def searchMatrix(matrix, target):
        if not matrix or target is None:
            return False
        ls = functools.reduce(lambda x, y: x + y, [row for row in matrix], [])
        print(ls)

        l, r = 0, len(ls)-1
        while l <= r:
            mid = l + (r-l)//2
            if ls[mid] < target:
                l = mid + 1
            elif ls[mid] > target:
                r = mid - 1
            else:
                return True
        return False
matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
target = 3
print(searchMatrix(matrix, target))


def maxDistance(grid):
    rows = len(grid)
    cols = len(grid[0])

    visited = [[0 for _ in range(cols)] for _ in range(rows)]
    # print(f"visited = {visited}")
    q = deque()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                q.append((r,c))
                visited[r][c] = 1
    
    dist = [[0 for _ in range(cols)] for _ in range(rows)] 
    distance = 0
    max_dist = 0
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]

    while len(q):
        l = len(q)
        for _ in range(l):
            r,c = q.popleft()
            if grid[r][c] == 0:
                dist[r][c] = distance
                max_dist = max(max_dist, distance)
            for i in range(4):
                rr = r+dr[i]
                cc = c+dc[i]
                if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
                    continue
                if visited[rr][cc]:
                    continue 
                visited[rr][cc] = 1
                q.append((rr,cc))
        distance+=1
    
    print(dist)
    return max_dist

grid = [[1,0,1],[0,0,0],[1,0,1]]
print(maxDistance(grid))


def containsCycle(grid):
    rows = len(grid)
    cols = len(grid[0])

    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]

    visited = [[0 for _ in range(cols)] for _ in range(rows)]

    def explore_neighbors(r,c, prevr, prevc, char):
        print(r, c, prevr, prevc )
        if visited[r][c]:
            return True
        visited[r][c] = 1
        print(visited)
        for i in range(4):
            rr = r + dr[i]
            cc = c + dc[i]
            if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
                continue
            if not(rr == prevr and cc == prevc) and grid[rr][cc] == char:
                if explore_neighbors(rr, cc, r, c, char):
                    return True
        return False

    for r in range(rows):
        for c in range(cols):
            if not visited[r][c]:
                if explore_neighbors(r, c, None, None, grid[r][c]):
                    return True
    return False


grid  = [["a","a","a","a"],["a","b","b","a"],["a","b","b","a"],["a","a","a","a"]]
print(containsCycle(grid))

def pacificAtlantic(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    pacific  = [[0 for _ in range(cols)] for _ in range(rows)]
    atlantic = [[0 for _ in range(cols)] for _ in range(rows)]

    dr = [1, -1, 0, 0 ]
    dc = [0, 0, -1, 1 ]
    
    def dfs(r, c, h, ocean):
        if r < 0 or c < 0 or r >= rows or c >= cols:
            return 
        elif matrix[r][c] < h:
            return 
        elif ocean[r][c] == 1:
            return 
        ocean[r][c] = 1
        h = matrix[r][c]
        for i in range(4):
            rr = r + dr[i]
            cc = c + dc[i]
            dfs(rr, cc, h, ocean)

    for r in range(rows):
        dfs(r, 0, -1, pacific)
        dfs(r, cols-1, -1, atlantic)
    for c in range(cols):
        dfs(0, c, -1, pacific)
        dfs(rows-1, c, -1, atlantic)
    
    result = []
    for r in range(rows):
        for c in range(cols):
            if pacific[r][c] == 1 and atlantic[r][c] == 1:
                result.append([r,c])
    
    print(result)

pacificAtlantic([[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]])


def rotten_oranges(grid):
    rows = len(grid)
    cols = len(grid[0])

    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]

    visited = [[0 for _ in range(cols)] for _ in range(rows)]
    q = deque()
    good_oranges = [0] 

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                visited[r][c] = 1
                q.append((r,c))
            if grid[r][c] == 1:
                good_oranges[0]+=1 
    
    print(good_oranges[0])
    
    move_count = 0
    nodes_in_current_layer = 1
    nodes_in_next_layer = [0] 

    def explore_neighbors(r,c):
        for i in range(4):
            rr = r + dr[i]
            cc = c + dc[i]
            if rr < 0 or cc < 0:
                continue
            if rr >= rows or cc >= cols:
                continue
            if visited[rr][cc] or grid[rr][cc] == 0:
                continue
            visited[rr][cc] = 1
            q.append((rr,cc))
            good_oranges[0]-=1
            nodes_in_next_layer[0] += 1

    while len(q):
        r,c = q.popleft()
        if not good_oranges[0]:
            return move_count
        explore_neighbors(r,c)
        nodes_in_current_layer -= 1 
        if nodes_in_current_layer == 0:
            nodes_in_current_layer = nodes_in_next_layer[0]
            nodes_in_next_layer = [0]
            move_count+=1 
    
    if good_oranges[0]:
        return -1
    else: 
        return move_count
    
grid = [[2,1,1],[0,1,1],[1,0,1]]
print(rotten_oranges(grid))

grid = [[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]] 
print(grid)  


def shortestBridge(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    visited = [[0 for _ in range(cols)] for _ in range(rows)] 

    q = deque()

    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]

    def dfs(r,c):
        if r < 0 or c < 0 or r >= rows or c >= cols:
            return 
        if visited[r][c] or matrix[r][c] == 0:
            return
        visited[r][c] = 1
        q.append((r,c))

        for i in range(4):
            rr = r + dr[i]
            cc = c + dc[i]
            dfs(rr, cc)

    found = 0
    for r in range(rows):
        if found:
            break
        for c in range(cols):
            if matrix[r][c] == 1:
                dfs(r, c)
                found = 1
                break

    print(q)
    move_count = 0
    while len(q):
        l = len(q)
        for _ in range(l):
            r,c = q.popleft()
            for i in range(4):
                rr = r+dr[i]
                cc = c+dc[i]
                if rr < 0 or cc < 0 or rr>=rows or cc >=cols:
                    continue
                if visited[rr][cc]:
                    continue
                if matrix[rr][cc] == 1:
                    return move_count
                visited[rr][cc] = 1
                q.append((rr,cc))
        move_count+=1
    

matrix = [[0,1,0],[0,0,0],[0,0,1]]

print(shortestBridge(matrix))


def minimumEffortPath(grid):
    rows = len(grid)
    cols = len(grid[0])

    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]

    visited =[ [0 for _ in range(cols)] for _ in range(rows)] 
    min_effort = float("-inf")
    curr_effort = 0
    sr = 0 
    sc = 0 
    prevr = None 
    prevc = None

    def dfs(r, c, curr_path):
        if r == rows-1 and c == cols-1:
            print(curr_path+[grid[r][c]] )
            return
        visited[r][c] = 1
        for i in range(4):
            rr = r+dr[i]
            cc = c+dc[i]
            if rr < 0 or cc < 0 or rr >= rows or cc >= cols:
                continue
            if visited[rr][cc]:
                continue
            dfs(rr, cc, curr_path+[grid[rr][cc]])
        visited[r][c] = 0
    curr_path = []
    dfs(sr, sc, [grid[sr][sc]])

    print(curr_path)


grid = [[1,2,2],[3,8,2],[5,3,5]]
minimumEffortPath(grid)

def validSudoku(board):
    
