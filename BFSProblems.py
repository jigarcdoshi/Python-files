from collections import defaultdict
from collections import deque
import string

class Nodes(object):
    def __init__(self, val, neighbors):
        self.val = val
        self.neighbors = neighbors

class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        q = deque([(beginWord, 1)])
        ls = string.ascii_lowercase
        visited = set()
        while q:
            word, length = q.popleft()
            if word == endWord:
                return length
            for i in range(len(word)):
                for j in ls:
                    if j not in word[i]:
                        newWord = word[:i] + j + word[i+1:]
                        if newWord not in visited and newWord in wordList:
                            q.append((newWord, length+1))
                            visited.add(newWord)
        return 0

    def canFinish2(self, numCourses, prerequisites):
        if not prerequisites:
            return True
        d = deque()
        course = defaultdict(list)
        preq = defaultdict(list)
        for i in prerequisites:
            c, p = i[0], i[1]
            course[c].append(p)
            preq[p].append(c) 
        
        print(course)
        print(preq)

        for i in range(numCourses):
            if i not in course:
                course[i] = []
        visited = []
        stack = []
        def topologicalSort(c):
            visited.append(c)
            for pre in course[c]:
                if pre not in visited:
                    topologicalSort(pre)
            stack.append(c)
            
        for i in course:
            if i not in visited:
                topologicalSort(i)
       
        while stack:
            print(stack.pop(), end="->")

        return True
       
    def canFinish(self, numCourses, prerequisites):
        graph = defaultdict(set)
        neighbors = defaultdict(set)
        for course, pre in prerequisites:
            graph[course].add(pre)
            neighbors[pre].add(course)
        stack = [n for n in range(numCourses) if not graph[n]]
        count = 0
        orderCourses = []
        while stack:
            node = stack.pop()
            # print(node, end="->")
            orderCourses.append(node)
            count += 1
            for n in neighbors[node]:
                graph[n].remove(node)
                if not graph[n]:
                    stack.append(n)
        if count == numCourses:
            return orderCourses
        else:
            return []    


       
sol = Solution()
# print(sol.canFinish(numCourses = 6, prerequisites = [ [5,0], [5,2], [2,3], [3,1], [4,1], [4,0] ] ))
# print(sol.canFinish(numCourses = 4, prerequisites = [ [1,0],[2,0],[3,1],[3,2] ] ))
# print(sol.ladderLength( beginWord = "hit",endWord   = "cog", wordList  = ["hot","dot","dog","lot","log","cog"]))

# print(sol.ladderLength( beginWord = "hot", endWord   = "dog", wordList  = ["hot","dog"]))

def dfs(node):
    
    visited = [] 
    stack = []
    def dfshelper(node):
        if node.val in visited:
            return
        visited.append(node.val)
        print(node.val, end="->")
        for i in node.neighbors:
            if i.val not in visited:
                dfshelper(i)
    dfshelper(node)
    return 

def bfs(node):
    queue = deque()
    queue.append(node)
    visited = [node.val]
    while queue:
        n = queue.popleft()
        print(n.val, end="->")
        for i in n.neighbors:
            if i.val not in visited:
                queue.append(i)
                visited.append(i.val)
    return
    
def printGraph(node):
    d = defaultdict(list)
    visited = []
    def printNode(node):
        if node.val in visited:
            return
        else:
            visited.append(node.val)
            for i in node.neighbors:
                d[node.val].append(i.val)
                printNode(i)

    printNode(node)
    for i in d:
        print(f"{i}->{d[i]}")
    return

def createNodesAndEdges(arr):
    nodes = []
    edges = []
    for idx, connectedVertexes in enumerate(arr):
        nodes.append(Nodes(idx, []))
        for vertex in connectedVertexes:
            edges.append((idx, vertex))
    print("Nodes are:")
    for i in nodes:
        print(i.val, end=" ")
    print("\nEdges are:")
    print(edges)

    for edge in edges:
        src, dest = edge
        nodes[src].neighbors.append(nodes[dest])

    return nodes
# nodes = createNodesAndEdges([[1],[2,3],[4,5],[5],[5,6],[6],[6]])
# printGraph(nodes[0])
# print("Following is Breadth First Traversal")
# bfs(nodes[0])
# print("\nFollowing is Depth First Traversal")
# dfs(nodes[0])

def findMinHeightTree(n, edges):
    d = defaultdict(list)
    visited = []
    for src,dest in edges:
        if dest not in d[src]:
            d[src].append(dest)
        if src not in d[dest]:
            d[dest].append(src)
    print(d)
    visited = []
    height = float("inf")
    stack = []
    paths = []
    def dfs_helper(node, path, start):
        # if all([i in visited for i in d[node]]):
        #     if start in path:
        #         paths.append(path)
        #     return
        # else:
        visited.append(node)
        print(node, end="->")
        for adj in d[node]:
            if adj not in visited:
                dfs_helper(adj, path+[adj], start)   
            
    heights = [0]*n
    for node in d:
        dfs_helper(node, [node], node)
        print(paths)
        print("\n")
        visited = []
        stack = []
        paths = []
    print(heights)

# findMinHeightTree(n = 6, edges = [[0, 3], [1, 3], [2, 3], [4, 3], [5, 4]])

def findItinerary(tickets):
    # print(tickets)
    d = defaultdict(list)
    din = defaultdict(int)
    dout = defaultdict(int)
    path = []

    for src, dest in tickets:
        d[src].append(dest)
        d[src].sort(reverse=True)
        if dest not in d:
            d[dest] = []
        dout[src] += 1
        if dest not in dout:
            dout[dest]=0
        din[dest] += 1
        if src not in din:
            din[src]=0 
    # print(d)
    # print(din)
    # print(dout)

    for i in din:
        if (din[i]-dout[i] > 1) or (dout[i]-din[i] > 1):
            # print(" No Eulierian path exists")
            return path
    # print("There exsists one Eulierian path..lets find it")

    def dfs_helper(airport):
        while dout[airport] != 0:
            dout[airport] -= 1
            next_airport = d[airport].pop()
            dfs_helper(next_airport)
        path.append(airport)

    dfs_helper("JFK")    
    return path[::-1]

# print(findItinerary([["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]))
# print(findItinerary([["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]))

def dungeonMaster(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    visited = [[0 for i in range(cols)] for j in range(rows)] 
    
    matrix[0][0] = 'S'
    dr = [-1,1,0,0]
    dc = [0,0,-1,1]

    rq = deque()
    cq = deque()

    rq.append(0)
    cq.append(0)
    visited[0][0] = True

    reached_end = False
    move_count = 0
    nodes_left_in_current_layer = 1
    nodes_in_next_layer = [0]
    def explore_neighbors(r, c, rows, cols):
        for i in range(4):
            rr = r+dr[i]
            cc = c+dc[i]
            if rr < 0 or cc < 0:
                continue
            if rr >= rows or cc >= cols: 
                continue
            if visited[rr][cc] or matrix[rr][cc] == "#":
                continue
            rq.append(rr)
            cq.append(cc)
            visited[rr][cc] = True
            nodes_in_next_layer[0] += 1

    while rq:
        r = rq.popleft()
        c = cq.popleft()
        if matrix[r][c] == "E":
            reached_end = True
            break
        explore_neighbors(r,c, rows, cols)
        nodes_left_in_current_layer -= 1
        if nodes_left_in_current_layer == 0:
            nodes_left_in_current_layer = nodes_in_next_layer[0]
            nodes_in_next_layer[0] = 0
            move_count += 1
    if reached_end:
        return move_count
    else:
        return -1

matrix = [
    ['S','.','.','#','.','.','.'],
    ['.','#','.','.','.','#','.'],
    ['.','#','.','.','.','.','.'],
    ['.','.','#','#','.','.','.'],
    ['#','.','#','E','.','#','.'],
]
print(dungeonMaster(matrix))

def topSort(numCourses, prerequisites):
    course = defaultdict(list)
    preq = defaultdict(list)
    for i in range(numCourses):
        course[i] = []
        preq[i] = []
    for c,p in prerequisites:
        course[c].append(p)
        preq[p].append(c)
    
    print(course, preq)
    visited = []
    stack = []
    def helper(c):
        visited.append(c)
        for p in preq[c]:
            if p not in visited:
                helper(p)
        stack.append(c)

    for p in preq:
        if p not in visited:
            helper(p)
    
    stack.reverse()
    print(stack)

topSort(4, [[1,0], [2,1], [3,0]])


def findRedundantConnection(edges):
    adjList = defaultdict(list)
    for src, dest in edges:
        adjList[src-1].append(dest-1)
        if dest-1 not in adjList:
            adjList[dest-1] = []
    print(adjList)

    parent = [-1]*len(adjList)

    def find_parent(i):
        if parent[i] == -1:
            return i 
        else:
            return find_parent(parent[i])

    def union(x,y):
        x_set = find_parent(x)
        y_set = find_parent(y)
        parent[y_set] = x_set    
    for edge in edges:
        src = edge[0]-1
        dest = edge[1]-1
        x = find_parent(src)
        y = find_parent(dest)
        if x == y:
            return edge
        else:
            union(x,y)
    return []


print(findRedundantConnection([[1,2],[2,3],[1,5],[3,4],[1,4]]))

def makeSquare(nums):
    summ = sum(nums)
    nums.sort(reverse=True)
    # sanity checks
    if summ%4 != 0:
        return False
    else:
        sidelen = summ//4
    visited = [0]*len(nums)
    usedindex = []
    sides = []
    def dfs(i, combination, indexes):
        if sum(combination) == sidelen:
            for idx in indexes:
                if idx in usedindex:
                    return 
            sides.append(indexes)
            for idx in indexes:
                visited[idx] = 1
                usedindex.append(idx)
        else:
            for j in range(i,len(nums)):
                if not visited[j] and nums[j]+sum(combination)<=sidelen:
                    dfs(j+1, combination+[nums[j]], indexes+[j])

    for i in range(0,len(nums)):
        if not visited[i]:
            dfs(i, [], [])
    
    print(sides)
    if len(sides) == 4 and sum(visited) == len(nums):
        return True
    else:
        return False

# print(makeSquare([1,1,2,2,2]))
# print(makeSquare([5,5,5,5,4,4,4,4,3,3,3,3]))
# print(makeSquare([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]))

def maxEquaRowsAfterFlips(matrix):
    eq_comps = defaultdict(int)
    for row in matrix:
        key = tuple(row)
        key_comp = tuple([1 - i for i in row])
        if key in eq_comps:
            eq_comps[key] += 1
        else:
            eq_comps[key_comp] += 1
    return max(eq_comps.values())
    # rows = len(matrix)
    # if not rows:
    #     return 0
    # cols = len(matrix[0])

    # allCombinations = []
    # def combinationCols(i, combination, count):
    #     if len(combination) == count:
    #         allCombinations.append(combination)
    #     else:
    #         for j in range(i, cols):
    #             combinationCols(j+1, combination+[j], count)
    
    # for k in range(1,cols+1):
    #     combinationCols(0,[],k)
    
    # # print(allCombinations)

    # def flipCol(colindex):
    #     flippedMatrix = [[0 for c in range(cols) ] for r in range(rows) ]

    #     for r in range(rows):
    #         for c in range(cols):
    #             flippedMatrix[r][c] = matrix[r][c]

    #     for c in colindex:
    #         for r in range(rows):
    #             if flippedMatrix[r][c] == 1:
    #                 flippedMatrix[r][c] = 0
    #             else:
    #                 flippedMatrix[r][c] = 1
    #     return flippedMatrix
  
    # maxdups = float('-inf')
    # dups = 0
    # for r in matrix:
    #     if sum(r) == 0 or sum(r) == cols:
    #         dups += 1
    # maxdups = max(maxdups, dups)

    # for combination in allCombinations:
    #     flippedMatrix = flipCol(combination)
    #     s = set()
    #     dups = 0
    #     for r in flippedMatrix:
    #         if sum(r) == 0 or sum(r) == cols:
    #             dups += 1
    #     maxdups = max(maxdups, dups)


    # print(maxdups)

matrix = [[0,0,0],
          [0,0,1],
          [1,1,0]]

# maxEquaRowsAfterFlips(matrix)


def findSubsequences(nums):
    nums.sort()
    print(nums)

    res = []
    def combinations(i, combination, depth, strtidx):
        if len(combination) == depth and combination not in res:
            res.append(combination)
        else:
            for j in range(i, len(nums)):
                combinations(j+1, combination+[nums[j]], depth, strtidx)

    temp = None
    for i in range(len(nums)):
        if nums[i]!= temp:
            combinations(i,[],2, i)
        temp = nums[i]

    print(res)

# findSubsequences([6,7,4,7])


def minSwapsCouples(row):
    couple = defaultdict(int)
    for i in range(len(row)):
        if i % 2 == 0:
            couple[i] = i+1
        else:
            couple[i] = i-1

    position = defaultdict(int)
    pos = 0
    for i in row:
        position[i] = pos
        pos+=1
    
    print(couple)
    print(position)
    swap = 0 

    for i,r in enumerate(row):
        if i % 2 == 0:
            if row[i+1] != couple[row[i]]:
                position[couple[row[i]]], position[row[i+1]]  = position[row[i+1]], position[couple[row[i]]]
                newrow = [0]*len(row)
                for key, val in position.items():
                    newrow[val] = key
                row = newrow
                print(position)
                print(row)
                swap+=1

    print(swap)       

# minSwapsCouples([0,2,4,6,7,1,3,5])


def canReach(arr, start):
    l = len(arr)
    visited = [0]*l 

    found = False 
    d = deque()
    d.append(start)
    visited[start] = 1 
    while d:
        idx = d.popleft()
        visited[idx] = 1
        if arr[idx] == 0:
            return True
        right_idx = idx+arr[idx] 
        left_idx =  idx-arr[idx]
        if (-1 < right_idx < l) and (not visited[right_idx]):
            d.append(right_idx)
        if (-1 < left_idx < l) and (not visited[left_idx]):
            d.append(left_idx)

    return False


# print(canReach(arr = [4,2,3,0,3,1,2], start = 0))
# print(canReach(arr = [3,0,2,1,2], start = 2))
# print(canReach(arr = [4,2,3,0,3,1,2], start = 5))

def wallsAndgates(rooms):
    rows = len(rooms)
    cols = len(rooms[0])
    
    rq = deque()
    cq = deque()

    def explore_neighbors(r1,c1, rows, cols, visited):
        dr = [1,-1,0,0]
        dc = [0,0,1,-1]
        for i in range(4):
            rr = r1+dr[i]
            cc = c1+dc[i]

            if rr < 0 or cc < 0:
                continue
            if rr >= rows or cc >= cols:
                continue
            if  visited[rr][cc] or rooms[rr][cc] == -1 or rooms[rr][cc] == 0:
                continue
            rq.append(rr)
            cq.append(cc)
            visited[rr][cc] = True 
            rooms[rr][cc] = min(rooms[rr][cc], 1+rooms[r1][c1])
            
    def updateMatrix(r,c, rows, cols):
        visited = [[0 for _ in range(cols)] for _ in range(rows)]
        print(visited)
        rq.append(r)
        cq.append(c)

        visited[r][c] = True
        while rq:
            r1 = rq.popleft()
            c1 = cq.popleft()
            explore_neighbors(r1,c1, rows, cols, visited)
        
    for r in range(rows):
        for c in range(cols):
            if not rooms[r][c]:
                updateMatrix(r,c, rows, cols)
    print(rooms)

rooms = [ [2147483647,  -1,  0,  2147483647],
  [2147483647, 2147483647, 2147483647,  -1],
  [2147483647,  -1, 2147483647,  -1],
  [0,  -1, 2147483647, 2147483647]
]
# wallsAndgates(rooms)


def dfsInMatrix(A):
    rows = len(A)
    cols = len(A[0])
    
    visited = [[0 for c in range(cols)] for r in range(rows)]
    dr = [1, -1, 0, 0]
    dc = [0, 0, -1, 1]
    d = {1:2, 2:1}
    def dfs(r, c, rows, cols, pr, pc):

        if 0 <= r < rows and 0 <= c < cols and d.get(A[pr][pc],-1) != A[r][c] and not visited[r][c]:
            visited[r][c] = True
            if r == rows-1 and c== cols-1:
                return True
            else:
                curr = A[r][c]
                s = set()
                s.add((r,c))
                print( s )
                if curr == 1:
                    return dfs(r,c+1, rows, cols, r, c) or dfs(r, c-1, rows, cols, r, c)
                elif curr == 2:
                    return dfs(r+1, c, rows, cols, r, c) or dfs(r-1, c, rows, cols, r, c)
                elif curr == 3:
                    return dfs(r, c-1, rows, cols, r, c) or dfs(r+1, c, rows, cols, r, c)
                elif curr == 4:
                    return dfs(r+1, c, rows, cols, r, c) or dfs(r, c+1, rows, cols, r, c)
                elif curr == 5:
                    return dfs(r-1, c, rows, cols, r, c) or dfs(r, c-1, rows, cols, r, c)
                elif curr == 6:
                    return dfs(r, c+1, rows, cols, r, c) or dfs(r-1, c, rows, cols, r, c)
                   
        return False
    
    # if A[rows-1][cols-1] not in [1,2,3,6]:
    #     return False
    # if A[0][0] in [4, 5]:
    #     return False
    return dfs(0,0,rows,cols,0,0)


# A = [[6,1,3],[4,1,5]]
# print(dfsInMatrix(A))

def findTargetSumWays2(nums, S):
    output = []
    l = len(nums)
    if not l:
        return output    
    def combination(j, path, l):

        if len(path) == l and sum(path) == S:
            output.append(path)
            return
        else:
            for i in range(j,l):
                combination(i+1, path+[nums[i]], l)
                combination(i+1, path+[-1*nums[i]], l)                
    combination(0, [], l)
    return output


def findTargetSumWays(nums, S):
    total_sum = sum(nums)
    target_sum = ( total_sum + S ) // 2
    dp = []
    nums=[0]+nums
    for i in range(0,len(nums)):
        row = [0]*(target_sum+1)
        if i == 0:
            row[0] = 1
            dp.append(row)
            continue
        for c in range(len(row)):
            if c == 0:
                row[c] = 1
                continue
            includingCurrentValue = 0 
            excludingCurrentvalue = 0 
            # print(nums[i], c)
            if nums[i] <= c:
                includingCurrentValue = dp[i-1][c-nums[i]]
            excludingCurrentvalue = dp[i-1][c]
            row[c] = includingCurrentValue + excludingCurrentvalue
        dp.append(row)
    r = len(dp)-1
    c = len(dp[0])-1
    count = 0
    nums = nums[1:]
    for i in range(0,len(nums)):
        if nums[i] != 0:
            break
        count+=1
    if not count:
        return dp[r][c]
    else:
        return (2**count) * dp[r][c]
    

# print(findTargetSumWays([1,0], 1))

def shortestPathBinaryMatrix(grid):
    rows = len(grid)
    cols = len(grid[0])

    visited = [[0 for c in range(cols)] for r in range(rows)]
    rq = deque()
    cq = deque()

    rq.append(0)
    cq.append(0)

    visited[0][0] = True
    nodes_left_in_current_layer = 1
    nodes_left_in_next_layer = [0] 
    move_count = 0 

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

# print(shortestPathBinaryMatrix([[0,0,0],[1,1,0],[1,1,0]]))

