from collections import defaultdict

class Node(object):
    def __init__(self, val = 0, neighbors = []):
        self.val = val
        self.neighbors = neighbors


class Solution(object):
    def cloneGraph(self, node):
        if not node:
            return node
        val = node.val
        visited = {}
        self.helper(node, visited)
        return visited[val]

    def helper(self, curr, visited):
        if curr.val in visited:
            return None
        else:
            visited[curr.val] = Node(curr.val)
            for i in curr.neighbors:
                self.helper(i, visited)
                visited[curr.val].neighbors.append(visited[i.val])  

def printGraph(node):
    # node = nodes[0]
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
        print(f"{i}-> {d[i]}")

def createNodesAndEdges(adjList):
    nodes = []
    edges = []
    #  go over adjList and create Nodes and edges
    for idx, connnectedVertices in enumerate(adjList):
        nodes.append(Node(idx+1,[]))
        for vertice in connnectedVertices:
            edges.append((idx+1, vertice))

    print(nodes)
    print(edges)
    # connect the nodes while looping through all edges 
    for eachPath in edges:
        src,dest = eachPath
        nodes[src-1].neighbors.append(nodes[dest-1])
    
    return nodes

adjList = [[2,4], [1,3], [2,4], [1,3]]
nodes = createNodesAndEdges(adjList)
printGraph(nodes[0])
sol = Solution()
printGraph(sol.cloneGraph(nodes[0]))

