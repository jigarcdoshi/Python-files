from collections import defaultdict
from collections import deque

class Node(object):
   def  __init__(self, val=0, neighbors=[]):
       self.val = val 
       self.neighbors = []


def printGraph(node):
    d = defaultdict(list)
    visited = []
    def printNode(n):
        if n.val in visited:
            return
        else:
            visited.append(n.val)
            for i in n.neighbors:
                d[n.val].append(i.val)
                printNode(i)

    printNode(node)
    for i in d:
        print(f"{i}->{d[i]}")

def connectedComponents(n, edges):
    #create an adjList from given information
    d = defaultdict(list)
    for i in n:
        d[i]=[]
    for edgePath in edges:
        src,dest = edgePath
        d[src].append(dest)
        d[dest].append(src)
    print(d)
    visited = [] 

    def dfs(node):
        if node in visited:
            return 
        else:
            visited.append(node)
            for n in d[node]:
                dfs(n)
    count = 0
    for i in d:
        if i not in visited:
            dfs(i)
            count+=1

    return count

def createNodesAndEdges(adjList):
    nodes = []
    edges = []

    for idx, connectedVertices in enumerate(adjList):
        nodes.append(Node(idx))
        for vertex in connectedVertices:
            edges.append((idx, vertex))
    print(nodes)
    print(edges)
    for eachPath in edges:
        src, dest = eachPath
        nodes[src].neighbors.append(nodes[dest])
    return (nodes,edges)

def bfs(n, edges, s, e):
    d = defaultdict(list)
    for i in range(n):
        d[i] = [] 
    for edgePath in edges:
        src, dest = edgePath
        d[src].append(dest)
        if dest not in d:
            d[dest].append(src)
    print(d)

    dq = deque()
    dq.append(0)
    visited = []
    visited.append(0)
    prev = [None]*n

    while dq:
        node = dq.popleft()
        print(node)
        neighbors = d[node]
        for i in neighbors:
            if i not in visited:
                dq.append(i)
                visited.append(i)
                prev[i] = node
    print(prev)
    path = []
    i = e
    while i:
        path.append(i)
        i=prev[i]
    path.reverse()
    print(path)


def getTreeCenter(n, edges):
    d = defaultdict(list)
    for i in range(n):
        d[i] = []
    for edgePath in edges:
        src, dest = edgePath
        d[src].append(dest)
        if dest not in d:
            d[dest].append(src)
    degree = defaultdict(int)
    leaves = []
    for i in d:
        degree[i] = len(d[i])
        if degree[i] == 0 or degree[i] == 1:
            degree[i] = 0
            leaves.append(i)
    count = len(leaves)
    print(d)
    print(degree)

    while count < n:
        new_leaves = []
        for node in leaves:
            for neighbor in d[node]:
                degree[neighbor] -= 1
                if degree[neighbor] == 1:
                    new_leaves.append(neighbor)
            degree[node] = 0
        count += len(new_leaves)
        leaves = new_leaves
    return leaves
        

def canFinish(numCourses, prerequisites):
    d = defaultdict(list)
    for i in range(numCourses):
        d[i] = []
    for course, preq in prerequisites:
        d[preq].append(course)
        if course not in d:
            d[course] = []
    print(d)

    def detectCycleInGraph(adjList):
        visited = [] 
        recStack = []

        def cyclicUtil(node, adjList):
            visited.append(node)
            recStack.append(node)
            for neighbor in adjList[node]:
                if neighbor not in visited:
                    if cyclicUtil(neighbor, adjList):
                        return True
                elif neighbor in recStack:
                    return True
            recStack.remove(node)
            return False 

        for i in adjList:
            if i not in visited:
                if cyclicUtil(i, adjList):
                    return True
        return False


    if detectCycleInGraph(d):
        return False

    visited = [] 
    result = [] 

    def dfs(course):
        visited.append(course)
        for neighbors in d[course]:
            if neighbors not in visited:
                dfs(neighbors)
        result.append(course)

    for course in d:
        if course not in visited:
            dfs(course)
        
    return len(result) == numCourses


def isGraphBipartite(edges):
    d = defaultdict(list)
    for i, v in enumerate(edges):
        d[i] = []
        for j in v:
            d[i].append(j)
    # print(d)

    color = defaultdict(int)

    def dfs(curr):
        for neighbor in d[curr]:
            if neighbor in color:
                if color[neighbor] == color[curr]:
                    return False
            else:
                color[neighbor] = ~color[curr]
                if not dfs(neighbor):
                    return False
        return True        


    for i in d:
        if not dfs(i):
            return False 
    return True


 
adjList =  [[9,7,11],[10,8],[12,3],[2,4],[3],[6],[5,7],[0,6,11],[1,12,9],[0,8,10],[1,9],[0,7],[2,8]]
edges = [[1,3], [0,2], [1,3], [0,2]]
isGraphBipartite(edges)
# nodes,edges = createNodesAndEdges(adjList)
# printGraph(nodes[0])
# # print(connectedComponents(n=5, edges = [[0, 1], [1, 2], [3, 4]]))
# bfs(len(nodes), edges, 0, 4)
# adjList = [[1],[0,2],[1,3,6,9],[4,5,2],[3],[3],[2,7,8],[6],[6],[2]]
# nodes,edges = createNodesAndEdges(adjList)
# print(getTreeCenter(len(nodes),edges))

# print(canFinish(numCourses = 2, prerequisites = [[1,0], [0,1]]))
