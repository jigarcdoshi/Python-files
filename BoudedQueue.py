
from collections import deque
from threading import Thread, Lock, Condition

# class BoundedQueue(): 
#     def __init__(self, capacity):
#         self.queue = deque()
#         self.capacity = capacity
#         self.lock = Lock()
#         self.space_available = Condition(self.lock)
#         self.data_available = Condition(self.lock)
                

#     def put(self, val): 
#         with self.lock: 
#             while len(self.queue) >= self.capacity: 
#                 self.space_available.wait()
            
#             self.queue.append(val)
#             self.data_available.notify()
        

#     def get(self): 
#         with self.lock: 
#             while len(self.queue) <= 0: 
#                 self.data_available.wait()

#             val = self.queue.popleft()
#             self.space_available.notify()
#             return val


# def producer(queue, values, stop):
#     for val in values: 
#         queue.put(val)
#     queue.put(stop)
    

# def consumer(queue, received, stop):
#     while True: 
#         val = queue.get()
#         if val is stop:
#             break
#         received.append(val)


# if __name__ == "__main__": 
#     queue = BoundedQueue(capacity=4)
#     received = []     
#     stop = {}

#     producer_thread = Thread(target=producer, args=(queue, range(10), stop))
#     consumer_thread = Thread(target=consumer, args=(queue, received, stop))

#     producer_thread.start()
#     consumer_thread.start()

#     producer_thread.join()
#     consumer_thread.join()

#     print(received)

class BoundedQueue():
    def __init__(self, capacity):
        self.queue = deque()
        self.capacity = capacity 
        self.lock = Lock()
        self.data_available = Condition(self.lock)
        self.space_available = Condition(self.lock)    
    
    def put(self, value):
        with self.lock: 
            while len(self.queue) >= self.capacity:
                self.space_available.wait()
            
            self.queue.append(value)
            self.data_available.notify()
    
    def get(self): 
        with self.lock: 
            while len(self.queue) <= 0: 
                self.data_available.wait()
                
            val = self.queue.popleft()
            self.space_available.notify()
            return val


def producer(queue, values, stop):
    for val in values:
        queue.put(val)
    
    queue.put(stop)

def consumer(queue, received, stop):
    while True: 
        val = queue.get()
        if val is stop:
            break
        received.append(val)
    

def main():
    queue = BoundedQueue(capacity=4)
    received = []
    stop = {}
    
    producer_thread = Thread(target=producer, args=(queue, range(10), stop))
    consumer_thread = Thread(target=consumer, args=(queue, received, stop))
    
    producer_thread.start()
    consumer_thread.start()
    
    producer_thread.join()
    consumer_thread.join()
    
    print(received)
    

if __name__ == "__main__":
    main()