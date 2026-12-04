
from collections import defaultdict
from collections import deque


class GraphNode(object):
    def __init__(self, val):
        self.val = val
        self.neighbors = []

def createNodesAndEdges(adjList):
    nodes = []
    edges = []
    for i, connectedVertices in enumerate(adjList):
        nodes.append(GraphNode(i))
        for vertex in connectedVertices:
            edges.append((i, vertex))
    print(nodes)
    print(edges)
    for eachPath in edges:
        src, dest = eachPath
        nodes[src].neighbors.append(nodes[dest])
    return (nodes, edges)


def printGraph(node): #Given a graph create AdjList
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
        print(f'{i}->{d[i]}')


def countComponents(n, edges):
    #from edgeList get adjList
    d = defaultdict(list)
    for i in range(n):
        d[i] = []
    for eachPath in edges:
        src,dest = eachPath
        d[src].append(dest)
        d[dest].append(src)
    
    for i in d:
        print(f"{i}->{d[i]}")
    visited = [False]*n

    def dfs(node):
        if visited[node]:
            return 
        else:
            visited[node]=True
            for i in d[node]:
                dfs(i)

    connectedComponent = 0
    for node in d:
        if not visited[node]:
            connectedComponent+=1
            dfs(node)
        
    return connectedComponent



def createNodesAndEdges2(adjList):
    nodes = []
    edges = []
    for i, connectedVertices in enumerate(adjList):
        nodes.append(GraphNode(i))
        for connectedNode in connectedVertices:
            edges.append((i, connectedNode))
    for edge in edges:
        src, dest = edge
        nodes[src].neighbors.append(nodes[dest])
    return nodes, edges

def printGraph2(node):
    visited = []
    d = defaultdict(list)
    def helper(node):
        if node.val in visited:
            return 
        else:
            visited.append(node.val)
            for i in node.neighbors:
                if i not in visited:
                    d[node.val].append(i.val)
                    helper(i)

    helper(node)
    for i,v in d.items():
        print(f'{i}->{v}')


def cloneGraph(node):
    
    def helper(curr, d):
        if curr.val in d:
            return 
        else:
            d[curr.val] = GraphNode(curr.val)
            for i in curr.neighbors:
                helper(i, d) 
                d[curr.val].neighbors.append(d[i.val])

    if not node:
        return 
    d={}
    helper(node, d)
    return d[node.val]


def canFinish(numCourses, prerequisites):
    d = defaultdict(list)
    for i in range(numCourses):
        d[i]= []
    for course, preq in prerequisites:
        d[preq].append(course)
        if course not in d:
            d[course] = []

    def cyclic():
        recStack = []
        visited = []

        def checkCycle(i):
            visited.append(i)
            recStack.append(i)
            for neighbor in d[i]:
                if neighbor not in visited:
                    if checkCycle(neighbor):
                        return True
                elif neighbor in recStack:
                    return True
            recStack.remove(i)
            return False
            
        for node in d:
            if node not in visited:
                if checkCycle(node):
                    return True
        return False
            
    if cyclic():
        return False

    visited = []
    result = []

    def dfs(course):
        visited.append(course)
        for neighbor in course:
            if neighbor not in visited:
                dfs(neighbor)
        result.append(course)

    for course in d:
        if course not in visited:
            dfs(course)
    
    return len(result) == numCourses


def courseScheduleII(numCourses, prerequisites):
    preqToCourse = defaultdict(set)
    courseToPreq = defaultdict(set)
    for courses, preq in prerequisites:
        courseToPreq[courses].append(preq)
        preqToCourse[preq].append(courses)

    stack = [course for course in courseToPreq if not courseToPreq[course]]
    result = []
    while len(stack):
        preq = stack.pop()
        result.append(preq)
        for course in preqToCourse[preq]:
            courseToPreq[course].remove(preq)
            if not courseToPreq[course]:
                stack.append(course)
        

adjList = [ [1,2],[0,2,4],[0,1,3],[2,4],[1,3] ]
# # [[1],[0,2],[1,3,6,9],[4,5,2],[3],[3],[2,7,8],[6],[6],[2]]
nodes, edges = createNodesAndEdges2(adjList)
printGraph(nodes[0])
print("--------------------")
printGraph2(nodes[0])

print("Cloning Graph")
newNode = cloneGraph(nodes[0])
printGraph2(newNode)
# print(countComponents(5, [[0,1],[1,2],[3,4]]))



