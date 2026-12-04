from time import monotonic, sleep
from threading import Thread, Lock

class RateLimiter(): 
    def __init__(self, capacity, rate_limit): 
        self.capacity = capacity
        self.rate_limit = rate_limit
        self.tokens = capacity  # start with bucket with all tokens
        self.last_updated_time = monotonic()
        self.lock = Lock()

    def _refill_bucket(self):
        now = monotonic()
        gap = now - self.last_updated_time
        self.tokens = min( self.capacity, 
                          self.tokens + gap * self.rate_limit )
        self.last_updated_time = now

    def _check_bucket(self): 
        if self.tokens < 1: 
            return False 
        else:
            self.tokens -= 1 
            return True

    def allow_request(self):
        with self.lock: 
            self._refill_bucket()
            return self._check_bucket()


limiter = RateLimiter(capacity=10, rate_limit=5)

def producer2(received, thread_num):
    requests = ["Request 1", 
                "Request 2",
                "Request 3",
                "Request 4",
                "Request 5",
                "Request 6",
                "Request 7",
                "Request 8",
                "Request 9",
                "Request 10"]
    for request in requests:
        sleep(0.2)
        if limiter.allow_request():
            received.append([thread_num, f"processing request {request}"])
            print(f"processing request {request} from thread {thread_num}")
        else:
            received.append([thread_num, f"too many requests {request}"])
            print(f"\ntoo many requests from thread {thread_num}")


if __name__ == "__main__":
    received = []
    threads = []
    for i in range(10): 
        thread = Thread(target=producer2, args=(received, i))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    # for resp in received:
    #     print(resp)