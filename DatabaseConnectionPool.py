from collections import deque
from threading import Lock, Thread, Condition


def db_connection():
    return 1

class ReleaseError(Exception):
    pass 

class ConnectionPool(): 
    def __init__(self, limit): 
        self.limit = limit 
        self.pool = deque()
        self.lock = Lock()
        self.no_conection_left = Condition(self.lock)
       
        for _ in range(self.limit):
            self.pool.append(db_connection())
            
    def acquire(self, connection_num):
        with self.lock: 
            if len(self.pool) <= 0:
                self.no_conection_left.wait()
            
            self.pool.pop(connection_num)
            
            
    def release(self, connection_num): 
        with self.lock: 
            if len(self.pool) == 0: 
                raise ReleaseError
            
            self.pool.remove(connection_num)
            self.conection_limit.notify()
import time

def onConnection(pool, connection_num):
     
    pool.acquire(connection_num)
    time.sleep(0.2)
    pool.release(connection_num)
    
def main():
    pool = ConnectionPool(10)
    
    for i in range(15): 
        thread = Thread(target=onConnection, args=(pool, i))
        thread.start()
    
    for _ in range(15):
        thread.join()
    
if __name__ == "__main__": 
    main()