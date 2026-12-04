print("Hello World!")

# Neetcode 1 Contains Duplicates 

def containsDuplicates(nums): 

    #  approach: create an empty set
    #  loop through the nums and add element in dict 
    #  if element is found in set then return true
    #  if not then add elemeent in set 
    #  if end of arr return false

    seen = set()
    for i in nums:
        if i in seen: 
            return True
        seen.add(i)
    return False

from collections import defaultdict

def validAnagram(s, t): 

    d = defaultdict(int)
    if len(s) != len(t): 
        return False
    for c in s: 
        d[c] += 1 

    for c in t: 
        if c not in d or d[c] == 0: 
            return False
        d[c] -=1 
    
    return True




import heapq
buildings = [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]]


cordinates = set()

for left, right, heights in buildings:
    for x in (left, right):
        cordinates.add(x)

print( cordinates )


def getSkyline(buildings: list[list[int]]) -> list[list[int]]:
    # All building edge coordinates
    xs = sorted({
        x
        for left, right, height in buildings
        for x in (left, right)
    })
    print(xs)

    # Map each starting coordinate to its buildings
    starts = {}
    for left, right, height in buildings:
        starts.setdefault(left, []).append((right, height))

    print(starts)

    # Entries: (-height, right)
    heap = []
    result = []
    prev_height = 0

    for x in xs:
        # Add buildings starting at x
        for right, height in starts.get(x, []):
            heapq.heappush(heap, (-height, right))

        # Remove expired tallest buildings
        while heap and heap[0][1] <= x:
            heapq.heappop(heap)

        # Current maximum height
        curr_height = -heap[0][0] if heap else 0

        # Record only changes in skyline height
        if curr_height != prev_height:
            result.append([x, curr_height])
            prev_height = curr_height

    return result


print(getSkyline(buildings))



