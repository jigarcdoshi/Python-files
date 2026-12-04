from collections import deque, defaultdict
from threading import Thread, Lock, Condition 
import time 
import random 

class ReadWriteLock(): 
    def __init__(self): 
        self.lock = Lock() 
        self.active_reader_threads = 0 
        self.writer_active = False
        self.condition = Condition(self.lock)
        
    def acquire_read(self): 
        with self.lock: 
            while self.writer_active: 
                self.condition.wait() 
        
            self.active_reader_threads += 1         
         
    def release_read(self): 
        with self.lock:    
            self.active_reader_threads -= 1
            if self.active_reader_threads == 0: 
                self.condition.notify_all()         
                
    
    def acquire_write(self):
        with self.lock: 
            while self.writer_active or self.active_reader_threads > 0: 
                self.condition.wait()
            self.writer_active = True
                
        
    def release_write(self): 
        with self.lock: 
            self.writer_active = False 
            self.condition.notify_all() 
             

def reader(rwlock): 
    rwlock.acquire_read()
    try: 
        print("Reading data started")
        time.sleep(0.3*random.randint(2, 10))
        print("Readig data done")
    finally: 
        rwlock.release_read()
    
def writer(rwlock): 
    rwlock.acquire_write()
    try:
        print("Writing")
        time.sleep(0.01*random.randint(2, 10))
        print("Writing Done")
    finally: 
        rwlock.release_write()
    
def main(): 
    received = [] 
    rwlock = ReadWriteLock() 
    
    thread1 = Thread(target=reader, args=(rwlock,)) 
    thread2 = Thread(target=reader, args=(rwlock,)) 
    thread3 = Thread(target=writer, args=(rwlock,)) 
    thread4 = Thread(target=writer, args=(rwlock,)) 
        
    
    thread1.start()
    thread2.start() 
    thread3.start()
    thread4.start()
    
    thread1.join()
    thread2.join() 
    thread3.join()     
    thread4.join()
    
if __name__=="__main__": 
    main()