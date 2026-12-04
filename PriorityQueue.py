from collections import deque 
import heapq 
from threading import Thread, Lock, Condition 


class PriorityQueue:
    def __init__(self):
        self.pqueue = [] 
        self.lock = Lock()
        self.data_available = Condition(self.lock)
        self.seq = 0

    def put(self, taskPriority, callback, *args, **kwargs):
        with self.lock:
            self.seq += 1
            heapq.heappush(self.pqueue, (-1*taskPriority, self.seq, callback, args, kwargs))
            self.data_available.notify()
                    
    def get(self):
        with self.lock: 
            while len(self.pqueue) <= 0: 
                self.data_available.wait()
            taskPriority, seq, callback, args, kwargs = heapq.heappop(self.pqueue)
        return (callback, args, kwargs)
           
        
def callback(i): 
    print(f"Working on task {i}")
    return "Working on task {i}"

def producer(tasklist, queue):
    for priority in tasklist: 
        queue.put(priority, callback, priority) 

def consumer(queue, received): 
    while True:
        callback, args, kwargs = queue.get()
        result = callback(*args, **kwargs)
        received.append(result)

def main():

    queue = PriorityQueue()
    received = []
    
    tasks = [
        [1,5,9],
        [2,4,7],
        [3,6,8]
    ] 
    producer_threads = [Thread(target=producer, args=(tasks[i], queue) ) for i in range(3)]
    consumer_threads = [Thread(target=consumer, args=(queue, received)) for i in range(4)]

    for p in producer_threads:
        p.start()

    for c in consumer_threads:
        c.start()

    for p in producer_threads:
        p.join()

    for c in consumer_threads:
        c.join()


if __name__ == "__main__": 
    main()


