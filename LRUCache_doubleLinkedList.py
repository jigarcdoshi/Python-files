from collections import defaultdict 

class Node(object): 
    def __init__(self, key, val):
        self.key = key
        self.val = val 
        self.left = None 
        self.right = None


def append(endNode, val):
    prev = endNode.left
    newNode = Node(val)
    endNode.left = newNode
    newNode.left = prev 
    newNode.right = endNode
    prev.right = newNode
    return newNode

def remove(node):
    prev = node.left 
    next = node.right
    prev.right = next 
    next.left = prev 
    del node


def popleft(startNode): 
    next = startNode.right
    startNode.right = next.right
    next.left = startNode
    val = next.val
    del next
    return 

class LRUCache(object): 

    def __init__(self, capacity):
        self.capacity = capacity 
        self.start = Node(-1)
        self.end = Node(-1)
        self.start.right = self.end 
        self.end.left = self.start 
        self.doubleLinkedList = self.start
        self.dict = {}
        self.length = 0
        

    def get(self, key):
        if key in self.dict:
            remove(self.dict[key])
            newNode = append(self.end, self.dict[key].val)
            self.dict[key] = newNode
            return self.dict[key].val
        return -1
    

    def put(self, key, value):
        if len(self.dict) < self.capacity:
            if key in self.dict:
                node = self.dict[key]
                remove(node)

        else:
            lruKey = popleft(self.start)
            del self.dict[lruKey]
        
        newNode = append(self.end, value)
        self.dict[key] = newNode
        return         


cache = LRUCache(2)

print(cache.put(1, 10) )
print(cache.put(2, 20) )
print(cache.get(1)     )   # 10
print(cache.put(3, 30) )
print(cache.get(2)     )   # -1
print(cache.put(4, 40) )
print(cache.get(1)     )   # -1
print(cache.get(3)     )   # 30
print(cache.get(4)     )   # 40