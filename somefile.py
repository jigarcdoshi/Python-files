from heapq import *
from collections import deque, defaultdict


def reorganize_string(s, k):
  d = defaultdict(int)
  q = deque()
  for c in s:
    d[c]+=1 

  maxHeap = []
  print(d)
  for char,freq in d.items():
    heappush(maxHeap, (-freq, char))
  
  result= []
  while len(maxHeap):
    freq, char = heappop(maxHeap)
    result.append(char)
    q.append((-freq+1, char))
    if len(q) == k:
      freq, char = q.popleft()
      if freq:
        heappush(maxHeap, (freq, char))
  
  print(result)
  return "".join(result) if len(result) == len(s) else ""



print(reorganize_string("Programming", 3))
