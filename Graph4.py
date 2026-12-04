from collections import defaultdict
from email.policy import default
class GraphNode(object):
    def __init__(self, val):
        self.val = val
        self.neighbors = []


def createNodesAndEdges(adjList):
    nodes = []
    edges = []
    d = defaultdict()

    for currNode, neighbors in enumerate(adjList):
        if currNode not in d:
            d[currNode] = GraphNode(currNode)
        for neighbor in neighbors:
            edges.append((currNode, neighbor))
            if neighbor not in d:
                d[neighbor] = GraphNode(neighbor)
        
    print(d)
    print(edges)
    

    for edge in edges:
        src, dest = edge
        d[src].neighbors.append(d[dest])
    return d, edges

def printGraph(node):
    d = defaultdict(list)
    visited = []

    def dfs(node):
        if node.val in visited:
            return 
        else:
            visited.append(node.val)
            for neighbor in node.neighbors:
                d[node.val].append(neighbor.val)
                dfs(neighbor)

    dfs(node)
    for i in d:
        print(f"{i}->{d[i]}")


def cloneGraph(node):
    if not node:
        return node
    visited = []
    my_dict = defaultdict()
    def dfs(node):
        if node.val in visited:
            return 
        else:
            my_dict[node.val] = GraphNode(node.val)
            visited.append(node.val)
            for neighbor in node.neighbors:
                dfs(neighbor)
                my_dict[node.val].neighbors.append(my_dict[neighbor.val])


    dfs(node)
    return my_dict


def detectCycleInGraph(adjList):
    yet_to_be_explored = set()
    currently_being_explored = set()
    completed = set()

    for val, nodes in adjList.items():
        yet_to_be_explored.add(nodes)
    
    def dfs(node):
        currently_being_explored.add(node)
        for neighbor in node.neighbors:
            if neighbor in completed:
                continue
            if neighbor in currently_being_explored:
                return True
            if dfs(neighbor):
                return True
        currently_being_explored.remove(node)
        completed.add(node)
        return False
            
    while len(yet_to_be_explored):
        node = yet_to_be_explored.pop()
        if dfs(node):
            return True
    return False


def courseSchedule(numCourses, prerequisites):

    # [[0,1],[1,3]]
      
    #   1 --> 0 
    #   3 --> 1 

    # adjList  = { 
    #     0 : []
    #     1 : [0]
    #     3:  [1] 
    # }

    d = defaultdict(list)
    for course, preq in prerequisites:
        d[preq].append(course)
        if course not in d:
            d[course] = []
    
    def cycle(adjList):
        white = set()
        gray = set() 
        black = set() 

        for i in adjList:
            white.add(i)

        def detectCycle(node):
            gray.add(node)
            for neighbor in adjList[node]:
                if neighbor in black:
                    continue
                if neighbor in gray:
                    return True
                if detectCycle(neighbor):
                    return True
            gray.remove(node)
            black.add(node)
            return False

        while len(white):
            node = white.pop()
            if detectCycle(node):
                return True
        return False

    if cycle(d):
        return False



def findOrder(numCourses, prereq):
    d = defaultdict(list)
    for i in range(numCourses):
        d[i] = []

    for course, preq in prereq:
        d[course].append(preq)
    
    print(d)

    visited = [0 for _ in d ]
    order = []
    def dfs(course):
        if visited[course]:
            return 
        else:
            visited[course] = 1
            for preq in d[course]:
                if not visited[preq]:
                    dfs(preq)
            order.append(course)
    
    for course in d:
        if not visited[course]:
            dfs(course)

    if len(order) != len(d):
        return []
    else:
        return order


print(findOrder(4, [[1,0],[2,0],[3,1],[3,2]]))

def countComponents(n, edges):
    d = defaultdict(list)
    for i in range(n):
        d[i] = []
    for src, dest in edges:
        d[src].append(dest)
        d[dest].append(src)
    count = 0 
    visited = [0 for _ in d ]
    print(d)
    
    def dfs(node):
        if visited[node]:
            return 
        else:
            visited[node] = 1
            for neighbor in d[node]:
                if not visited[neighbor]:
                    dfs(neighbor)
                                
    for node in d:
        if not visited[node]:
            count = count+1
            dfs(node)
    
    return count 

n = 5
edges = [[0,1],[1,2],[3,4]]
print(countComponents(n, edges))

tickets = [["JFK","SFO"],["JFK","ATL"],
           ["SFO","ATL"],["ATL","JFK"],
           ["ATL","SFO"], ["JFK", "BOM"],
           ["BOM", "PUNE"], ["PUNE", "JFK"],
           ["BOM", "CHEN"], ["CHEN", "DEL"], 
           ["DEL", "JFK"]
          ] 

def reconstructItinerary(tickets):
    d = defaultdict(list)
    dIn = defaultdict(int)
    dOut = defaultdict(int)
    
    for src, dest in tickets:
        d[src].append(dest)
        dOut[src] += 1
        dIn[dest] += 1
        if dest not in d:
            d[dest] = []
    
    print(d)
    print(dIn)
    print(dOut)

    path = []
    for i in dIn:
        if (dIn[i] - dOut[i] > 1) or (dOut[i] - dIn[i] > 1):
            return path 
    print("There exsists a Eulearan Path. Lets find it .. ")

    def dfs(airport):
        while dOut[airport]:
            dOut[airport] -= 1
            next_airport = d[airport].pop()
            dfs(next_airport)
        path.append(airport)

    dfs("BOM")
    print(path[::-1])

reconstructItinerary(tickets)

from collections import defaultdict, deque


def isGraphBipartite(graph):
    d = defaultdict(list)
    color = defaultdict(int)    
    
    for i, v in enumerate(graph):
        d[i] = []
        for j in v: 
            d[i].append(j)
   
    def dfs(node):
        for neighbor in d[node]:
            if neighbor in color:
                if color[neighbor] == color[node]:
                    return False
            else:
                color[neighbor] = ~color[node]
                if not dfs(neighbor):
                    return False
        return True 

    for i in d:
        if not dfs(i):
            return False
    return True
            
graph = [[],[2,4,6],[1,4,8,9],[7,8],
            [1,2,8,9],[6,9],[1,5,7,8,9],
            [3,6,9],[2,3,4,6,9],
            [2,4,5,6,7,8]]
print(isGraphBipartite(graph))

graph = [[1,3],[0,2],[1,3],[0,2]]
print(isGraphBipartite(graph))


def redundantConnection(edges):

    d = defaultdict(list)
    for src, dest in edges:
        if src not in d:
            d[src] = True
        if dest not in d:
            d[dest] = True
    if len(edges) == len(d):
        print("There definetely exists a cycle.. now lets find it!")
    else:
        print("No Cycle!. What do you want me to find :) ")

    parents = [-1]*(len(d)+1)
    def findParent(i):
        if parents[i] == -1:
            return i
        else:
            return findParent(parents[i])

    for src, dest in edges:
        parent_src = findParent(src)
        parent_dest = findParent(dest)
        if parent_src == parent_dest:
            return [src, dest]
        else:
            parents[parent_dest] = parent_src
    return []


def gardenNoAdj(N, paths):
    d = defaultdict(list)
    for src, dest in paths:
        d[src].append(dest)
        d[dest].append(src)

    print(d)
    result = [0 for _ in range(N)]
    
    for i in range(1, N+1):
        color = [0 for i in range(5)]
        for child in d[i]:
            child_color = result[child-1]
            color[child_color] = 1
        for j in range(1,5):
            if color[j] == 0:
                result[i-1] = j
                break
    return result

print(gardenNoAdj( 3, [[1,2],[2,3],[3,1]] ))


def cloneGraph2(node):
    if not node:
        return None 
    d = defaultdict(GraphNode)
    def dfs(node):
        if node in d:
            return
        else: 
            d[node] = GraphNode(node.val)
            for neighbor in node.neighbors:
                dfs(neighbor)
                d[node].neighbors.append(d[neighbor])
 
    dfs(node)
    return d[node]


def detectCycleinGraph(prereq):

    d = defaultdict(list)
    white = set() 
    gray = set()
    black = set() 

    for course, preq in prereq: 
        d[course].append(preq)
        if preq not in d:
            d[preq] = []

    '''
    1: 2 
    2: 3 
    3: 4, 5
    4: 
    5: 3, 6
    6 : 
    '''

    for i in d:
        white.add(i)

    def iscycle(course):
        white.remove(course)
        gray.add(course)
        for preq in d[course]:
            if preq in black:
                continue
            if preq in gray:
                return True
            if iscycle(preq):
                return True
        gray.remove(course)
        black.add(course)
        return False
        

    for i in white: 
        if iscycle(i):
            return True
    
    if len(black) == len(d):
        return False
    

def findOrder2(numCourses, prerequisites):
    d = defaultdict(list)
    for course, preq in prerequisites: 
        d[course].append(preq)
        if not preq in d: 
            d[preq] = [] 
    
    def detectCycle(adjList):
        return False

    order = []
    visited = set() 

    def dfs(node):
        if node in visited:
            return
        else:
            visited.add(node)
            for neighbor in d[node]: 
                if neighbor not in visited:
                    dfs(neighbor)
        order.append(node)

    for i in d:
        if i not in visited:
            dfs(i)

    if detectCycle(d):
        print(" There is cyclic dependency, \
            it will not be possible to finish all courses")
        return [] 
    else: 
        return order


print(findOrder2(numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]))


def isGraphBipartite(graph):

    d = defaultdict(list)
    for i, v in enumerate(graph):
        d[i]= []
        for j in v: 
            d[i].append(j)
    
    color = defaultdict(int)

    def dfs(node):
        for neighbor in d[node]:
            if neighbor in color:
                if color[neighbor] == color[node]:
                    return False
            else: 
                color[neighbor] = ~color[node]
                if not dfs(neighbor):
                    return False
        return True
        
    for i in d:
        if not dfs(i):
            return False
    return True


# adjList = {
#     0 : [1,2],
#     1 : [0,2,4,5]
#     2 : 
# }

def graphTraversal(nodeList):
    d = defaultdict(list)

    for node, neighbors in enumerate(nodeList):
        for neighbor in neighbors: 
            d[node+1].append(neighbor)
            if neighbor not in d:
                d[neighbor] = []
    print(d)

    currPath = []
    def dfs(node):
        if node in visited:
            return 
        visited.add(node)
        currPath.append(node)
        for neighbor in d[node]:
            if neighbor not in visited:
                dfs(neighbor)

    visited = set()
    for node in d:
        if node not in visited:
            dfs(node)

    print(currPath)


def cloneGraph(node):
    d = defaultdict()
    given_val = node.val
    visited = set()
    def dfs(curr):
        if curr in visited:
            return
        else:
            new_node = GraphNode(curr.val)
            visited.add(curr)
            d[new_node.val] = new_node
            for neighbor in curr.neighbors:
                dfs(neighbor)
                d[new_node.val].neighors.append( d[neighbor.val])

            

    dfs(node)
    return d[given_val]


adjList = [[2,4],[1,3],[2,4],[1,3]]
graphTraversal(adjList)


'''
1: 2 
2: 3 
3: 4, 5
4: 
5: 3, 6
6 : 
'''

def canFinish(prerequisites):
    d = defaultdict(list)
    for course, preq in prerequisites:
        d[course].append(preq)
        if preq not in d:
            d[preq] = []
    
    white = set()
    grey = set()
    black = set()
    
    def detectCycle():

        def isCycle(course):
            grey.add(course)
            for preq in d[course]:
                if preq in black:
                    continue
                if preq in grey:
                    return True
                if isCycle(preq):
                    return True
            grey.remove(course)
            black.add(course)
            return False
            

        for course in white:
            white.remove(course)
            if isCycle(course):
                return True
        
        if len(black)  == len(d):
            return False 
    for course in d:
        white.add(course)

    

    if not detectCycle():
        return True
    else:
        return False



def graphBfs(edgeList): 
    adjList = defaultdict(list)

    for src,dest in edgeList:
        adjList[src].append(dest)
        adjList[dest].append(src)

    print(adjList)

    def bfs(start, dest): 
        q = deque()
        q.append(start)
        visited = set()

        visited.add(start)
        distance = 0 
        while len(q):
            print("distance = ", distance)
            for _ in range(len(q)):
                curr = q.popleft()
                if curr == dest:
                    return distance
                print(curr, end=" ")
                for neighbor in adjList[curr]: 
                    if neighbor not in visited:
                        visited.add(neighbor)
                        q.append(neighbor)
            distance += 1 
    dist = bfs(1,5)
    print(dist)

    visited=set()
    res = []
    def dfs(node):
        if node in visited:
            return
        res.append(node)
        visited.add(node)
        for neighbor in adjList[node]: 
            if neighbor not in visited:
                dfs(neighbor)

    dfs(4)
    print(res)



adjList = {
    0: [1,2],
    1: [0,3],
    2: [0,3],
    3: [1,2,4,5],
    4: [3],
    5: [3]
}





edgeList = [(0,1),(0,2),(1,3),(2,3),(3,4),(3,5) ]
graphBfs(edgeList)

adjList = [ [1,2],[0,2,4,5],[0,1,3],[2,4],[1,3] ]
nodes, edges = createNodesAndEdges(adjList)
printGraph(nodes[0])



courses = [(0,1),(1,2)]

def canFinish(courses): 
    d = defaultdict(list)
    
    for course, preq in courses:
        d[course].append(preq)
        if preq not in d:
            d[preq] = []    

    order = []
    def dfs(course): 
        if course in visited: 
            return
        visited.add(course)

        for preq in d[course]:
            if preq not in visited:
                dfs(preq)

    visited = set()
    for course in d:
        dfs(course)

    return order

print( canFinish(courses))








# print("---------------------------------------------------------")
# new_adj_list = cloneGraph(nodes[0])
# printGraph(new_adj_list[0])
# adjList = [ [1],[2,5],[4],[2],[3]]
# nodes, edges = createNodesAndEdges(adjList)
# new_adj_list = cloneGraph(nodes[0])
# printGraph(new_adj_list[0])
# # print(detectCycleInGraph(new_adj_list))