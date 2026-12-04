
import time
import threading

class TokenBucket:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.lock = threading.Lock()
        self.createBucket()

    def createBucket(self):
        with self.lock:
            self.tokens = float(self.capacity)
            self.last_refill = time.monotonic()
            print(self.last_refill)

    def _refillBucket(self):
        now = time.monotonic()
        print(now)
        elapsed = now - self.last_refill
        print(elapsed)
        self.tokens = min(
            self.capacity,
            self.tokens + elapsed * self.refill_rate
        )
        self.last_refill = now

    def refillBucket(self):
        with self.lock:
            self._refillBucket()

    def handleRequest(self):
        with self.lock:
            self._refillBucket()
            if self.tokens < 1:
                return False

            self.tokens -= 1
            return True

    def allow(self):
        return self.handleRequest()


limiter = TokenBucket(
    capacity=50,
    refill_rate=25
)

if limiter.handleRequest():
    print("202 Accepted")
else:
    print("429 Too Many Requests")


if __name__ == "__main__":
    limiter = TokenBucket(capacity=2, refill_rate=1)

    for request_number in range(1, 4):
        if limiter.handleRequest():
            print(f"Request {request_number}: 202 Accepted")
        else:
            print(f"Request {request_number}: 429 Too Many Requests")

    time.sleep(1.1)  # Wait for about one token to refill

    if limiter.handleRequest():
        print("Request 4 (after waiting): 202 Accepted")
    else:
        print("Request 4 (after waiting): 429 Too Many Requests")



# class TokenBucket: 
#     def __init__(self, capacity, rate_limit): 
#         self.capacity = capacity 
#         self.rate_limit = rate_limit
#         self.last_refill = time.monotonic()
#         self.tokens = capacity
       

#     def refill_bucket(self):
#         now = time.monotonic()
#         elapsed = now - self.last_refill
#         self.tokens = min(
#             self.capacity, self.tokens + elapsed*self.rate_limit)
#         self.last_refill = now

#     def handle_request(self):
#         self.refill_bucket()
#         if self.tokens >= 1:
#             self.tokens -=1 
#             return True
#         return False 


# limiter = TokenBucket(capacity=2, refill_rate=1)
# if limiter.handle_request():
#     print("202 OK Status")
# else: 
#     print("429 too many requests")



# async def process_portfolio_analytics(user):

#     portfolio = await get_user_portfolio(user) 

#     securities = []
#     for position in portfolio:
#         securities.append(position.security) 

#     for security in securities: 
#         security_metadata, market_data = asyncio.gather (
#             get_security_metadata(security), 
#             get_market_data(security)
#         )

#     result = await calculate_risk(
#         portfolio,
#         security_metadata,
#         market_data
#     )

#     return result

from collections import deque 
from threading import Lock, Condition



class BoundedQueue(): 

    def __init__(self, capacity):
        self.queue = deque()
        self.capacity = capacity 
        self.lock = Lock()
        self.space_available = Condition(self.lock)
        self.data_available = Condition(self.lock)
        
    def put(self, val ):
        with self.lock:
            while len(self.queue) >= self.capacity:
                print("reached capacity waiting...")
                self.space_available.wait()
            self.queue.append(val)
            print(self.queue)
            print("Hey data available .. notify consumer")
            self.data_available.notify()
            return True
            
    
    def get(self):
        with self.lock:
            while len(self.queue) == 0:
                print("Consumer - No data Available .. waiting..")
                self.data_available.wait()

            val = self.queue.popleft()
            print(self.queue)
            print("Hey space available.. notify producer")
            self.space_available.notify()
            return val 


def producer(queue, values, stop):
    for value in values:
        queue.put(value)
    queue.put(stop)

def consumer(queue, received, stop):
    while True:
        value = queue.get()
        if value is stop:
            break
        received.append(value)

if __name__ == "__main__":
    queue = BoundedQueue(capacity=2)
    received = []
    stop = object()

    producer_thread = threading.Thread(
        target=producer,
        args=(queue, range(5), stop)
    )
    consumer_thread = threading.Thread(
        target=consumer,
        args=(queue, received, stop)
    )

    producer_thread.start()
    consumer_thread.start()

    producer_thread.join()
    consumer_thread.join()

    print("Received:", received)