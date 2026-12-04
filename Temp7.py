from collections import defaultdict, deque
from threading import Thread, Lock, Condition 

class Node(): 
    def __init__(self, val): 
        self.val = val
        
class LRUCache(): 
    def __init__(self, capacity): 
        self.capacity = capacity 
        self.queue = deque()
        self.map = {}
        self.lock = Lock() 
   
    def get(self, key): 
        with self.lock: 
            if key not in self.map: 
                return -1 
            else: 
                self.queue.remove(key)
                self.queue.append(key)
                
                return self.map[key]
    
    def put(self, key, value): 
        with self.lock: 
            if key in self.map: 
                self.queue.remove(key)
            else: 
                if len(self.queue) == self.capacity: 
                    lruKey = self.queue.popleft()
                    del self.map[lruKey]
                    
            self.queue.append(key)
            self.map[key] = value
    
def producer(cache, values, key):
    for val in values: 
        cache.put(key+str(val), val)


import random
import time 

def consumer(cache, received, key):
    
    for _ in range(20):
        lookup_key = key + str(random.randint(0, 9))  # includes both 1 and 10
        val = cache.get(lookup_key)
        if val != -1: 
            received.append(val) 
        time.sleep(0.01)
        

def main():
    producer_threads = []
    consumer_threads = [] 
    cache = LRUCache(5)
    received = []
    for i in range(2): 
        prefix = "Thread_"+str(i)+"_"
        producer_thread = Thread(target=producer, args=(cache, range(10), prefix ))
        consumer_thread = Thread(target=consumer, args=(cache, received, prefix ))
        producer_threads.append(producer_thread)
        consumer_threads.append(consumer_thread)
        producer_thread.start()
        consumer_thread.start()
        

    for thread in producer_threads+consumer_threads:
        thread.join()
    
    print(received)

if __name__ == "__main__":
    main()