from collections import deque
from threading import Thread, Lock, Condition
import time
import random 

class Connection():
    def __init__(self, connection): 
        self.connection = connection
        print(f"connected to Db with {self.connection}... executing query")


class ConnectionPool(): 
    def __init__(self, capacity): 
        self.capacity = capacity
        self.queue = deque()
        self.lock = Lock()
        self.connection_available = Condition(self.lock)
        for i in range(self.capacity):
            self.queue.append(Connection(i+1))
    
    def acquire(self): 
        with self.lock: 
            while len(self.queue) == 0:
                print("no conection available please wait")
                self.connection_available.wait()
            
            return self.queue.popleft()
            
    def release(self, connection):
        with self.lock:
            self.queue.append(connection)
            print("yay connection available")
            self.connection_available.notify()

def worker(pool):
    connection = pool.acquire()
    time.sleep(0.01*random.randint(0, 9)) 
    pool.release(connection)     

def main(): 
    
    threads = []
    pool= ConnectionPool(10)
    
    for i in range(20): 
        thread = Thread(target=worker, args=(pool,))
        thread.start()
        threads.append(thread)
    
    for thread in threads: 
        thread.join() 
        
if __name__=="__main__":
    main()
            