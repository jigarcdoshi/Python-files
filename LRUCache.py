from collections import deque
from collections import defaultdict
from collections import OrderedDict

# class LRUCache(object):
    
#     def __init__(self, capacity):
#         self.capacity = capacity
#         self.d = defaultdict(int)
#         self.dq = deque()

#     def get(self, key):
#         if key not in self.d:
#             return -1
#         else: 
#             for i in range(len(self.dq)):
#                 if self.dq[i] == key:
#                     self.dq.remove(key)
#                     self.dq.append(key)
#                     return self.d[key]
        

#     def put(self, key, value):
#         od = OrderedDict
#         if len(self.dq) == self.capacity:
#             self.d.pop(self.dq.popleft())
#             self.dq.append(key)
#         else:
#             self.dq.append(key)
#         self.d[key] = value
#         # return self.d, self.dq



# Your LRUCache object will be instantiated and called as such:



# ["LRUCache","put","put","get","put","put","get"]
# [[2],[2,1],[2,2],[2],[1,1],[4,1],[2]]


class LRUCache(): 
    def __init__(self, capacity): 
        self.queue = deque()
        self.map = defaultdict(int)
        self.capacity = capacity

    def get(self, key):
        if key not in self.map: 
            return -1 
        else: 
            self.queue.remove(key)
            self.queue.append(key)
            return self.map[key]

    def put(self, key, value): 
        if key in self.map:
            self.queue.remove(key)  
        else: 
            if len(self.queue) >= self.capacity:
                oldkey = self.queue.popleft()
                del(self.map[oldkey])
        self.map[key] = value 
        self.queue.append(key)


cache = LRUCache(2)
print(cache.put(2, 1))
print(cache.put(2, 2))
print(cache.get(1)  )    # returns 1
print(cache.put(3, 3))    # evicts key 2
print(cache.get(2)  )    # returns -1 (not found)
print(cache.put(4, 4))    # evicts key 1
print(cache.get(1)  )    # returns -1 (not found)
print(cache.get(3)  )    # returns 3
print(cache.get(4)  )    # returns 4