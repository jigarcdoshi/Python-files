nums1 = [1,2,3, 0, 0, 0]
m = 3 
nums2 = [2,5,6] 
n = 3

def mergeSortedArray(nums1, m, nums2, n):
    i = m-1 
    j = n-1 
    k = len(nums1)-1 
    
    while j >= 0:
        if i >= 0 and nums1[i] >= nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1  
        k -= 1

    return nums1

nums1 = [2, 0]
nums2 = [1]
m = 1
n = 1

print(mergeSortedArray(nums1, m, nums2, n))

class LinkedList(object):
    def __init__(self, val):
        self.val = val 
        self.next = None


arr = [1,2,3,4,5]

def createLinkedList2(arr): 
    temp = [] 
    for i in arr: 
        node = LinkedList(i)
        temp.append(node)

    i = 0
    start = temp[0]
    while i < len(temp)-1:     
        temp[i].next = temp[i+1]
        i+=1 

    return start

def createLinkedList(arr): 
    start = None
    node = start
    for i in arr: 
        if start is None: 
            start = LinkedList(i)
            continue
        node = start
        while node.next:
            node = node.next
        node.next = LinkedList(i)
    return start

ll = createLinkedList(arr)
ll2 = createLinkedList2(arr)

def printLinkedList(ll): 
    node = ll
    while node:
        print(node.val, end="->")
        node = node.next

printLinkedList(ll)
printLinkedList(ll2)

arr1 = [1, 2, 4]
arr2 = [1, 3, 4]

list1 = createLinkedList2(arr1)
list2 = createLinkedList2(arr2)
print("")
printLinkedList(list1)
print("")
printLinkedList(list2)

def mergeTwoSortedList(list1, list2):
    
    dummy = LinkedList(-1)
    node3 = dummy
    node1, node2 = list1, list2 

    while node1 and node2: 
        if node1.val <= node2.val: 
            node3.next = node1
            node1 = node1.next    
        else:
            node3.next = node2 
            node2 = node2.next

        node3 = node3.next
        
    node3.next = node1 if node1 else node2 

    return dummy.next

printLinkedList(mergeTwoSortedList(list1, list2))


# Squares of a Sorted Array
nums = [-4,-1,0,3,10]
[0, -1, 3, 4, 10]
# Output: [0,1,9,16,100]
# Explanation: After squaring, the array becomes [16,1,0,9,100].
# After sorting, it becomes [0,1,9,16,100].

def sortedSquare(nums): 
    result = [0] * len(nums)
    left = 0 
    right = len(nums)-1 
    pos = len(nums)-1 

    while pos >=0 :
        if abs(nums[left]) > abs(nums[right]):
            result[pos] = nums[left] ** 2
            left += 1
        else:
            result[pos] = nums[right] ** 2 
            right -= 1
        pos -= 1 
    return result

print( sortedSquare(nums) )


def intervalListIntersection(firstList, secondList): 
    
    i = 0 
    j = 0 
    result = []
    while i < len(firstList) and j < len(secondList):
        start1, end1 = firstList[i]
        start2, end2 = secondList[j]
        
        if end1 >= start2 or end2 >= start1: 
            intersectionBegin = max( start1, start2 )
            intersectionEnd = min( end1, end2 )
            if(intersectionBegin <= intersectionEnd):
                result.append([intersectionBegin, intersectionEnd])    
        if end1 < end2: 
            i+=1 
        else:
            j+=1 

    return result

[2, 3]
[0, 5]
firstList = [[0,2],[5,10],[13,23],[24,25]]
secondList = [[1,5],[8,12],[15,24],[25,26]]
print(intervalListIntersection(firstList, secondList))

from collections import  Counter
s = "aaaaabbbbbbccccc"
c = Counter(s)
print(c["a"])

def takeCharacters( s, k ): 

    if k == 0:
        return 0

    c = Counter(s)
    if (c["a"] < k or c["b"] < k or c["c"] < k ):
        return -1 

    def checkString(left, right):
        c = Counter(left + right)
        if c["a"] >= k and c["b"] >=k and c["c"] >=k:
            return True 
        else:
            False

    left = 0 
    right = len(s)

    minLength = float("inf")
    
    while left < len(s):
        right = len(s)
        if(left==6):
            print("here")
        leftSide = s[:left]
        while right >= left:
            rightSide = s[right:]
            print(leftSide)
            print(rightSide)
            print("-----")
            if( len(leftSide+rightSide) >= k*3 and  checkString(leftSide, rightSide)):
                minLength = min(minLength, len(leftSide+rightSide))
            right -= 1 
        left += 1

    return minLength

s = "aabbccca"
k = 2
print( takeCharacters(s, k) )


def mergeIntervals(intervals):

    intervals = sorted(intervals)
    print(intervals)

    result = [intervals[0]]
    
    for i in range(1,len(intervals)):
        top_start, top_end = result.pop()
        c_start, c_end = intervals[i]
        if c_start <= top_end <= c_end: 
            result.append( [top_start, c_end] )
        else:
            result.append([top_start, top_end])
            result.append([c_start, c_end])
    return result

intervals = [
    [[1,3],[2,6],[8,10],[15,18]],
    [[1,4],[4,5]],
    [[4,7],[1,4]]
]

for interval in intervals:
    print(mergeIntervals(interval))


def meetingRooms(intervals):
    if len(intervals) <= 1:
        return True

    intervals = sorted(intervals)

    prev_end = interval[1][1]
    for curr_start, curr_end in intervals[1:]:
        if curr_start < prev_end:
            return False
        prev_end = curr_end
    return True


intervals = [
    [[0,30],[5,10],[15,20]],
    [[7,10],[2,4]]
]

for interval in intervals:
    print(meetingRooms(interval))

import heapq

def meetingRooms2(intervals):
   
    if not intervals:
        return 0 
    
    intervals = sorted(intervals)
    endTimes = []
    for start, end in intervals: 
        if len(endTimes) and endTimes[0] <= start: 
            heapq.heappop(endTimes)
        heapq.heappush(endTimes, end)

    return len(endTimes)

intervals = [[9,10],[4,9],[4,17]]
print( meetingRooms2(intervals) )



def meetingRooms3(intervals, n): 

    curr_room = 0 
    endtimes = []
    intervals = sorted(intervals)

    for start, end in intervals: 
        if len(endtimes) < n: 
            heapq.heappush(endtimes, (end, curr_room, 1))
            curr_room += 1
        else:
            top_end, curr_room, count = heapq.heappop(endtimes)
            diff = end - start
            heapq.heappush(endtimes, (top_end+diff, curr_room, count+1))

    result = None
    curr_count = 0
    for _, curr_room, count in endtimes:
        if count >= curr_count:
            if result is None:
                result = curr_room
            else:
                result = min(result, curr_room)
            curr_count = count

    return result


print(meetingRooms3([[1,20],[2,10],[3,5],[4,9],[6,8]], 3))


from collections import deque, defaultdict

class LRUCache(object): 
    def __init__(self, capacity):
        self.dq = deque()
        self.capacity = capacity
        self.lookup = defaultdict(int)
        pass

    def get(self, key):
        if key in self.lookup:
            self.dq.remove(key) 
            self.dq.append(key)
            return self.lookup[key]
        else:
            return -1

    def put(self, key, val):
        if len(self.dq) < self.capacity:
            if key in self.lookup:
                self.dq.remove(key)
        else:
            key = self.dq.popleft()
            del self.lookup[key]
        
        self.dq.append(key)
        self.lookup[key] = val
        return  


# Ok so the idea is I will use a dictionary ot quicky look up the key and
# a deque (double ended queue) 
# to see if element is present in LRU cache a dict lookup will be O(1) operation
# then we loop over the deque to find the element and remove it and place it in right
# when inserting, first we check if size of queue is full
# if it is not we insert it to right of deque,
# if deque is full we delete the element form left, remove the key  then insert new key
# in dict and insert element to right  
# when we try to get the element


cache = LRUCache(2)

print(cache.put(1, 10) )
print(cache.put(2, 20) )
print(cache.get(1)     )   # 10
print(cache.put(3, 30) )
print(cache.get(2)     )   # -1
print(cache.put(4, 40) )
print(cache.get(1)     )   # -1
print(cache.get(3)     )   # 30
print(cache.get(4)     )   # 40



def transform(x):
    print(f"Processing {x}")
    return x * 2

records = [transform(x) for x in range(3)]

def transform(x):
    print(f"Processing {x}")
    return x * 2

records = (transform(x) for x in range(3))
next(records)

def get_records():
    for i in range(1000):
        yield {"id": i, "amount": i * 10}

records = get_records()

processed = (
    {"id": row["id"], "amount": row["amount"] * 2}
    for row in records
)

result = list(processed)



from concurrent.futures import ThreadPoolExecutor
import time

def fetch_data(account_id):
    time.sleep(2)  # Simulate waiting for database/network
    return f"Account {account_id}"

with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(fetch_data, [101, 102, 103]))

print(results)

from concurrent.futures import ProcessPoolExecutor
import os 

def transform(value):
    return sum(i * i for i in range(value))

if __name__ == "__main__":
    values = [1_000_000, 2_000_000, 3_000_000, 4_000_000]

    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(transform, values))

    print(results)

    print(os.cpu_count())