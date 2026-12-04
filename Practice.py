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
        while len(pqueue) and pqueue[0][0] <= start:
            heapq.heappop(pqueue)

        heapq.heappush(pqueue, (end, start))
        rooms_required = max(rooms_required, len(pqueue))
    

    return rooms_required

intervals = [[0, 30], [5, 10], [15, 20]]
intervals = [[7, 10], [2, 4]]
print( meetingRooms(intervals) )

def SubArraySumEqualsK(arr, k): 

    prefix_sum = {0:1}
    running_sum = 0 
    count = 0 
    for value in arr: 
        running_sum += value 
        needed_sum = running_sum - k 
        count = count + prefix_sum.get(needed_sum, 0)

        if running_sum not in prefix_sum:
            prefix_sum[running_sum] = 1 
        else: 
            prefix_sum[running_sum] += 1 

        return count

funcs = []
for i in range(3):
    funcs.append(lambda i=i : i)

print([f() for f in funcs])

def inner():
    yield 1
    yield 2

def outer():
    yield 0
    yield from inner()
    yield 3

gen = outer()

print(next(gen))
print(list(gen))
# print(list(gen))


numbers = [10, 20, 30]

it1 = iter(numbers)
it2 = iter(it1)

print(next(it1))
print(next(it2))
print(next(it1))

from dataclasses import dataclass
@dataclass 

class trade:
    symbol:str
    qty: int 

t1 = trade("AAPL", 100)
t2 = trade("AAPL", 100)

print(t1 == t2)
print(t1 is t2)

trades = {t1, t2}
print(len(trades))