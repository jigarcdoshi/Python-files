board = [["A","B","C","E"],
         ["S","F","C","S"],
         ["A","D","E","E"]] 

word = "ABCCED"


def wordSearch(board, word): 
    rows = len(board)
    cols = len(board[0])

    def explore_neighbors(r,c, visited, idx):
        dr = [1, -1, 0,  0]
        dc = [0,  0, 1, -1]
        # right, left, down, up

        if idx == len(word):
            return True
          
        for i in range(len(dr)): 
            rr = r + dr[i]
            cc = c + dc[i]

            if rr < 0 or rr >= rows or cc < 0 or cc >= cols:
                continue
            if visited[rr][cc] or board[rr][cc] != word[idx]:
                continue

            if board[rr][cc] == word[idx]:
                visited[rr][cc] = 1
                if explore_neighbors(rr, cc, visited, idx+1 ):
                    return True
                else:
                    visited[rr][cc] = 0


    for r in range(rows):
        for c in range(cols): 
            if board[r][c] == word[0]:
                visited = [[0 for _ in range(cols) ] for _ in range(rows)]
                visited[r][c] = 1
                if explore_neighbors(r,c, visited, 1):
                    return True
    return False
    

print(wordSearch(board, word))

grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]


def numberOfIslands(grid): 
    if not grid: 
        return 0 
    rows = len(grid)
    cols = len(grid[0])

    count = 0
    visited = [[False for _ in range(cols)] for _ in range(rows)]

    def dfs(r,c):
        dr = [1, -1, 0, 0]
        dc = [0, 0, -1, 1]

        for i in range(len(dr)):
            rr = r + dr[i]
            cc = c + dc[i]

            if (0 <= rr < rows and 0 <= cc < cols
                and not visited[rr][cc]
                and grid[rr][cc] == "1"):

                visited[rr][cc] = True
                dfs(rr, cc)


    for r in range(rows):
        for c in range(cols):
            if not visited[r][c] and grid[r][c] == "1":
                visited[r][c] = True
                count += 1 
                dfs(r,c)

    return count




print("--------------") 


def decorator(func):
    print("A")

    def wrapper():
        print("B")
        func()
        print("C")

    return wrapper

@decorator
def hello():
    print("D")

print("E")
hello()



import time
import functools

def measure_time(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            duration = time.perf_counter() - start
            print(f"{func.__name__} took {duration:.3f}s")

    return wrapper


@measure_time
def calculate_portfolio_risk(trades):
    return sum(trade["exposure"] for trade in trades)


trades = [
    {"exposure": 100000},
    {"exposure": 250000},
    {"exposure": 150000}
]

result = calculate_portfolio_risk(trades)
print(result)



from functools import wraps
import time
def retry(retries):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            while (retries > 0):
                try:
                    result = func(*args, **kwargs)
                    if(result):
                        return result
                except:
                    if(retries == 0):
                        return None
                    retries -= 1  

                
        return wrapper 
    return decorator



@retry(2)
def unstable():
    print("hello done")




def timerDecorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end= time.perf_counter()
        return (result, end-start) 
    
    return wrapper

@timerDecorator
def add(a,b):
    time.sleep(1)
    return a+b

result, timed = add(1,2)
print(result)
print(timed)

def decorator1(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper 

@decorator1
def baseFunction(): 
    print("hello world!")

baseFunction()
def decorator1(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Decorator 1 - Before")
        func(*args, **kwargs)
        print("Decorator 1 - After")
    return wrapper


def decorator2(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Decorator 2 - Before")
        func(*args, **kwargs)
        print("Decorator 2 - After")
        
    return wrapper


@decorator1
@decorator2
def calculate_risk():
    print("Actual risk calculation")


calculate_risk()

'''
@log_execution
@measure_time
@validate_input
def calculate_portfolio_risk(trades):
    return sum(t["exposure"] for t in trades)
'''


def generate_numbers():
    print("Starting")
    yield 10 
    print("continuing")
    yield 20 
    print("Finishing")
    yield 30 


gen = generate_numbers()

print(next(gen))
print(next(gen))
print(next(gen))

import copy

original = [
    [10, 20],
    [30, 40]
]

shallow = copy.copy(original)
print(original)
print(shallow)
del shallow[0][0]
print(original)
print(shallow)
print("---------------")


class RiskLimit:
    def __init__(self, limit):
        self._limit = limit

    @property
    def limit(self):
        return self._limit

    @limit.setter
    def limit(self, value):
        if value <= 0:
            raise ValueError("Risk limit must be positive")
        self._limit = value