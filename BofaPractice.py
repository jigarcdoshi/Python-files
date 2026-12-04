class A(object):
    def __init__(self):
        super().__init__()
        print("A")
        

class B(A):
    def __init__(self):
        super().__init__()
        print("B")
        

class C(A):
    def __init__(self):
        super().__init__()
        print("C")
                
class D(B, C):
    def __init__(self):
        super().__init__()
        print("D")
                
d = D()

print(d)


class TradeMeta(type):
    def __new__(mcls, name, bases, namespace):
        print(mcls)
        print(name)
        print(bases)
        print(namespace)
        if "processTrade" not in namespace:
            raise TypeError("process trade must be defined")
        return super().__new__(
            mcls, name, bases, namespace
        )
class EquityTrade(metaclass=TradeMeta):
    def __init__(self):
        pass 
    def processTrade(self):
        print("process Trade")

# class noEquityTrade(metaclass=TradeMeta):
#     def __init__(self):
#         pass 




class Trade():
    def __init__(self, price):
        self.price = price 

    @property
    def price(self):
        return self.price 

    @price.setter
    def price(self, val):
        if val > 0: 
            self.price = val 
        else:
            raise TypeError("Price cannot be negative")

import threading
import time

counter = 0 
lock = threading.Lock()

def increment(): 
    global counter
    with lock:
        for i in range(5):
            current = counter
            time.sleep(0.1)
            counter = current+1

threadA = threading.Thread(target=increment)
threadB = threading.Thread(target=increment)

threadA.start()
threadB.start()

threadA.join()
threadB.join()

print(counter)

increment()


import tracemalloc

tracemalloc.start()

snapshot1 = tracemalloc.take_snapshot()

trades = [i for i in range(1_000_000)]

snapshot2 = tracemalloc.take_snapshot()

for stat in snapshot2.compare_to(
    snapshot1, "lineno"
)[:5]:
    print(stat)

import heapq 

def meetingRooms(intervals): 

    if not intervals: 
        return 0 
    # [0, 30], [5, 10], [15, 20]]
    intervals = sorted(intervals)
    firststart, firstend = intervals[0]
    pqueue = [(firstend, firststart)]
    rooms_required = 1

    for start, end in intervals[1:]:
        while len(pqueue) and pqueue[0][0] < start:
            heapq.heappop(pqueue)

        heapq.heappush((end, start))
        rooms_required = max(rooms_required, len(pqueue))
    

    return rooms_required

intervals = [[0, 30], [5, 10], [15, 20]]
print( meetingRooms(intervals) )