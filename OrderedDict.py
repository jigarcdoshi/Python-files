from collections import OrderedDict
import random
import heapq
# from sortedcontainers import SortedList


heap = [random.randint(1,10) for _ in range(20)]
print(heap)
heap2 = []
for i in heap:
    heap2.append(i)
print(heap2)

print ("--------------------------------------")
heapq.heapify(heap)
print(heap)

j = []
for i in heap2:
    heapq.heappush(j, i)

print ("--------------------------------------")
print(j)

print(len(heap))

for i in range(len(heap)):
    print(heapq.heappop(heap))

print("Before:\n") 

d={5:6,7:8,100:101,1:2,3:4}
print(d.items())

od = OrderedDict() 
od[1] = 1
od[3] = 2
od[2] = 3
od[0] = 4
for key, value in od.items(): 
    print(key, value) 
  
print("\nAfter:\n") 
od['c'] = 5
for key, value in od.items(): 
    print(key, value) 

# from collections import OrderedDict
# d = OrderedDict()

# arr = [1,3,4,5,2,4,2,3]
# j=0 
# for i in arr:
#     d[i]= j
#     j+=1 

# print(d)

# print ("Index with a tuple")
# d1 = OrderedDict()
# d1[(1,2)] = "tuple"
# d1[(1,3)] = "sadasd"
# d1[(2,4)] = "jjj"
# d1[(2,3)] = "jjj2"

# print ("New dictionary contents")
# print ("Key",' : ',"Value")
# for x,y in d.items():
#     print( x,y )
# print ("")# Print blank line