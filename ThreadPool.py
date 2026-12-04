from threading import Thread, Lock, Condition
from collections import deque


def add(val1, val2):
    if isinstance(val1, (int, float)) and isinstance(val2, (int, float)):
        return val1 + val2 
    else: 
        raise ValueError

def populateQueue(): 
    queue = deque()
    tasks = [
        (add, (1, 2), {}),
        (add, (1, 2), {}),
        (add, (2, 2), {}),
        (add, (3, 2), {}),
        (add, (5, 2), {}),
        (add, ("asd", "asdas"), {}),
        (add, (45, 2), {}),
        (add, (41, 2), {}),
        (add, (132, 2), {}),
        (add, ("asd", "asdas"), {}),
        (add, ("asd", "asdas"), {}),
    ]
    queue.extend(tasks)
    return queue


class ThreadPool(): 
    def __init__(self, num_workers): 
        self.queue = populateQueue()
        self.workers = []
        self.lock = Lock()
        self.task_available = Condition(self.lock)
        self.result = []
        for i in range(num_workers):
            thread = Thread(target = self.startProcessing)
            self.workers.append(thread)
            thread.start()

    def startProcessing(self):
        while True: 
            with self.lock:
                while not len(self.queue): 
                    self.task_available.wait() 
                task, args, kwargs = self.queue.popleft()
            try:
                result = task(*args, **kwargs)
                self.result.append(result)
            except ValueError as e:
                print(f"task failed {e}")


