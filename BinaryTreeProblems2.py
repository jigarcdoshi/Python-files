from collections import defaultdict, deque
from typing import Sequence


class TreeNode:
  def __init__(self, val):
    self.val = val
    self.left, self.right = None, None
    self.next = None

  # level order traversal using 'next' pointer
  def print_level_order(self):
    nextLevelRoot = self
    while nextLevelRoot:
      current = nextLevelRoot
      nextLevelRoot = None
      while current:
        print(str(current.val) + " ", end='')
        if not nextLevelRoot:
          if current.left:
            nextLevelRoot = current.left
          elif current.right:
            nextLevelRoot = current.right
        current = current.next
      print()

def traverse(root):
  result = []
  q = deque()
  q.append(root)
  while len(q):
    levelSize = len(q)
    currentLevel = []
    for _ in range(levelSize):
      node = q.popleft()
      currentLevel.append(node.val)
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
    result.append(currentLevel)
  return result

def zigzagtraversal(root):
  result = [] 
  q = deque()
  q.append(root)
  level = 0 
  while len(q):
    levelSize = len(q)
    currentLevel = deque()
    for _ in range(levelSize):
      node = q.popleft()
      if level%2 == 0:
        currentLevel.append(node.val)
      else:
        currentLevel.appendleft(node.val)
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
    level+=1
    print(currentLevel)
    result.append(list(currentLevel))

  return result

def find_level_averages(root):
  result = []
  if not root:
    return result
  q = deque()
  q.append(root)
  while len(q):
    levelSize = len(q)
    currLevel = []
    for _ in range(levelSize):
      node = q.popleft()
      currLevel.append(node.val)
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
    result.append(sum(currLevel)/len(currLevel))
  return result

def find_minimum_depth(root):
  result = []
  if not root:
    return result
  q = deque()
  q.append(root)
  depth = 1
  while len(q):
    levelSize = len(q)
    for _ in range(levelSize):
      node = q.popleft()
      if node.left == None and node.right == None:
        return depth
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
    depth+=1 
  return depth

def connect_level_order_siblings(root):
  if root is None:
    return
  q = deque()
  q.append(root)
  while len(q):
    prev = None 
    levelSize = len(q)
    for _ in range(levelSize):
      node = q.popleft()
      if prev:
        prev.next = node 
      prev = node 
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
  
  return root 

def connect_all_level_order_siblings(root):
  if not root:
    return None 
  q = deque()
  q.append(root)
  # lastNode = None
  prev = None
  while len(q):
    levelSize = len(q)
    lastNode = None
    for _ in range(levelSize):
      node = q.popleft()
      if prev is not None:
        prev.next = node
      prev = node
      lastNode = node
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
    prev = lastNode
  
  return root

def tree_right_view(root):
  result = []
  if root is None:
    return result
  # level Order Traversal 
  q = deque()
  q.append(root)
  while len(q):
    levelSize = len(q)
    for i in range(levelSize):
      node = q.popleft()
      if node.left:
        q.append(node.left)
      if node.right:
        q.append(node.right)
      if i == levelSize-1:
        result.append(node)

  return result


def has_path(root, sum):
  if not root:
    return False
  
  def dfs(node, sum):
    if not node:
      return False 
    if node.left == None and node.right == None and sum == node.val:
        return True
    return dfs(node.left, sum-node.val) or dfs(node.right, sum-node.val)

  return dfs(root, sum)

def find_paths(root, sum):
  result = []
  if not root:
    return result
  def dfs(node, path, sum):
    if not node:
      return 0
    if sum == node.val and node.left == None and node.right == None:
      result.append(path+[node.val])
    dfs(node.left, path+[node.val], sum-node.val)
    dfs(node.right, path+[node.val], sum-node.val)

  dfs(root, [], sum)
  return result


def find_sum_of_path_numbers(root):
  if not root:
    return -1
  result = [0]
  
  def dfs(node, path):
    if not node:
      return 
    if node.left == None and node.right == None:
      path.append(node.val)
      summ = 0 
      for i,v  in enumerate(reversed(path)):
        summ += v*(10**i)
      result[0]+=summ

    dfs(node.left,path+[node.val])
    dfs(node.right,path+[node.val])

  dfs(root, [] )
  return result[0]

def find_path(root, sequence):
  if not root:
    return False
  
  def dfs(node, sequence, i, n):
    if not node:
      return False
    if i == n-1 and node.left == None and node.right == None:
      return node.val == sequence[i]
    if node.val == sequence[i]:
      return dfs(node.left, sequence, i+1, n) or dfs(node.right, sequence, i+1, n)
    else:
      return False
    
  return dfs(root, sequence, 0, len(sequence))


def count_paths(root, S):
  
  if not root:
    return -1
  def dfs_include(node, summ):
    if not node:
      return 0
    count= 0
    if node.val == summ:
      count+= 1 

    count += dfs_include(node.left, summ-node.val) 
    count += dfs_include(node.right, summ-node.val)

  return count_paths(root.left, S) + \
        dfs_include(root, S-root.val) + \
        count_paths(root.right, S)
  

def height_of_tree(root):
  if not root:
    return 0 
  return 1+max(height_of_tree(root.left), height_of_tree(root.right))




def max_subtree(root):
  if not root:
    return 0 
  leftSubtree = max_subtree( root.left )
  rightSubtree = max_subtree( root.right )

  maxPathfromLeft = max(0, leftSubtree)
  maxPathfromRight = max( 0, rightSubtree)

  localMaximum = maxPathfromLeft + maxPathfromRight + root.val
  print(localMaximum) 

  return max(maxPathfromLeft, maxPathfromLeft) + root.val


class MedianOfAStream:
  def __init__(self):
    self.arr = []

  def insert_num(self, num):
    if not len(self.arr) or num > self.arr[-1]:
      self.arr.append(num)
      print(self.arr)
      return 
    if num <= self.arr[0]:
      self.arr = [num]+self.arr
    else:
      pos = self.binary_search_pos(num)
      self.arr[0:pos]+[num]+self.arr[pos+1:]
    print(self.arr)
  
  def binary_search_pos(self, num):
    l = 0 
    r = len(self.arr)-1
    
    while l <= r:
      mid = (l+r)//2
      if self.arr[mid]  == num:
        while self.arr[mid] == num:
          mid+=1 
        return mid
      if num < self.arr[mid]:
        r = mid 
      else:
        l = mid
     

  def find_median(self):
  
    if len(self.arr) == 1:
      return self.arr[0]

    mid = len(self.arr)//2
    if len(self.arr) %2 == 0:
      return ( self.arr[mid-1] + self.arr[mid] )/2 
    else:
      return self.arr[mid]


def subsets(arr):
  
  result = []

  def combinations(i, combination, d):
    if len(combination) == d:
      result.append(combination)
    else:
      for j in range(i, len(arr)):
        combinations(j+1, combination+[arr[j]], d)
      
  for d in range(len(arr)+1):
    combinations(0, [], d)

  print(result)

def find_subsets(nums):
  subsets = [[]]
  for curr in nums:
    for i in range(len(subsets)):
      set1 = list(subsets[i])
      set1.append(curr)
      subsets.append(set1)
    
  return subsets

# subsets([1,3])


def duplicate_subsets(nums):
  sorted(nums)
  subsets = [[]]
  startindex = 0 
  endindex = 0 
  for i in range(len(nums)):
    startindex = 0 
    if i > 0 and nums[i-1] == nums[i]:
      startindex = endindex+1
    endindex = len(subsets)-1
    for j in range(startindex, endindex+1):
      set1 = list(subsets[j])
      set1.append(nums[i])
      subsets.append(set1)
  
  return subsets

print(duplicate_subsets([1,3,3, 5]))


def permutation(nums):
  if len(nums) == 0:
    return [] 
  if len(nums) == 1:
    return [nums]
  result = []
  for i in range(len(nums)):
    curr = nums[i]
    remList = nums[:i] + nums[i+1:]
    for p in permutation(remList):
      result.append([curr] + p )
  return result



for p in permutation([1,2,3,4]):
  print(p)

#           ab7c 
#        ab7c, Ab7c 
# ab7c aB7c    Ab7c AB7c

nums = [1,2,3]
def cartesianProduct(nums): 
  res = []
  def f(nums, k, currPath ): 
    if k==0: 
      res.append(currPath)
      return 
    for i in nums:
      f(nums, k-1, currPath+[i])
      
  f(nums, 3, [])
  print(len(res))
  print(res)

cartesianProduct(nums)
print("aaaaa")


def string_permutation_change_case(sstr):
  result = [sstr]
  startindex = 0 
  endindex = 0  
  for i in range(len(sstr)): 
    startindex = 0 
    if sstr[i].isdigit():
      continue
    endindex = len(result)-1 
    for j in range(startindex, endindex+1):
      set1 = list(result[j])
      set1[i] = set1[i].swapcase()
      result.append("".join(set1))
  return result

print(string_permutation_change_case('ab7c') ) 


def generate_valid_parentheses(num):
  result = []

  def dfs(combination, ro, rc, co, cc ):
    if ro == 0 and rc == 0:
      result.append("".join(combination))
      return 
    else:
      if ro > 0:
        dfs(combination + ['('], ro-1, rc, co+1, cc)
      if rc > 0 and cc < co :
        dfs(combination + [')'], ro, rc-1, co, cc+1)
    

  combination = []
  remaining_open_brackets = num
  remaining_close_brackets = num
  count_open = 0
  count_close = 0 
  dfs(combination, remaining_open_brackets, remaining_close_brackets, count_open, count_close)
  return result

print(generate_valid_parentheses(1))
print(generate_valid_parentheses(2))
print(generate_valid_parentheses(3))
print(generate_valid_parentheses(4))


def generate_generalized_abbreviation(word):
  result = []
  combination = ''
  def compress(comb):
    return comb 

  def dfs( combination, i):
    if len(combination) == len(word):
      result.append(compress(combination))
      print(combination)
      return 
    else: 
      for j in range(i, len(word)):
        dfs(combination+word[j], j+1)
        dfs(combination+'1', j+1)

  for i,c in enumerate(word):
    dfs(combination+c, i+1)
    dfs(combination+'1', i+1)

  print(result)
  return result
 
generate_generalized_abbreviation("BAT")


def diff_ways_to_evaluate_expression(input):
  result = []
  operators = "+-*"
  def helper(inp):
    expression = [(o in inp) for o in operators]
    temp = []
    if any(expression):
      for i, v in enumerate(inp):
        if v in operators:
          for p in helper(inp[:i]):
            for q  in helper(inp[i+1:]):
              if v == '*':
                temp.append(p*q)
              if v == "+":
                temp.append(p+q)
              if v == "-":
                temp.append(p-q)
      # print(temp)
    else:
      temp.append(int(inp))
    # print(temp)
    return temp 
  result = helper(input)
  print(result)
  return result

diff_ways_to_evaluate_expression("1+2*3")


def find_unique_trees_permutations(n):
  
  def permutations(arr):
    if len(arr) == 0:
      return []
    if len(arr) == 1:
      return [arr]
    result = []
    for i in range(len(arr)):
      m = arr[i]
      remList = arr[:i] + arr[i+1:]  
      for p in permutations(remList):
        result.append([m]+p)
    return result

  nums = [i for i in range(1,n+1)]
  print(nums)
  for p in permutations(nums):
    print(p)


def find_unique_trees_recursive(start, end):
  result = []
  if start > end:
    result.append(None)
    return result

  for i in range(start, end+1):
    leftSubtTrees = find_unique_trees_recursive(start, i-1)
    rightSubTress = find_unique_trees_recursive(i+1, end)
    for lt in leftSubtTrees:
      for rt in rightSubTress:
        curr = TreeNode(i)
        curr.left = lt 
        curr.right = rt 
        result.append(curr)
  return result

def find_unique_trees(n):
  if n <= 0:
    return []
  for node in  find_unique_trees_recursive(1, n):
    print("Level order traversal: " + str(traverse(node)))

find_unique_trees(3)


def binary_search_prob_1(arr, key):
  if arr[0] > arr[-1]:
    arr = arr[::-1]
  l = 0 
  r = len(arr)-1 
  while l <= r:
    m = (l+r)//2
    if arr[m] == key:
      return True
    elif arr[m] < key:
      l=m+1 
    else:
      r=m-1 
  return False

#Use Binary search template 3
def binary_search_prob_2(arr, key):
  if key < arr[0]:
    return 0 
  if key >= arr[-1]:
    return -1
  l = 0 
  r = len(arr)-1
  while l+1 < r :
    m = (l+r)//2
    if arr[m] == key: 
      return m 
    if arr[m] < key:
      l=m
    else:
      r=m 
  return r 


def binary_search_prob_3(arr, key):
  keyval = ord(key)-ord('a')
  print(keyval)
  
binary_search_prob_3(['a','b'], 'c')

def binary_search_prob_4(arr, key):

  def findleftIndex(nums, key):
    l = 0
    r = len(nums)-1
    while l<=r:
      m = (l+r)//2
      if nums[m] == key:
        if m == 0 or (m > 0 and nums[m-1] !=key):
          return m
        if nums[m-1] == key:
          r = m
      elif nums[m]<key:
        l=m+1
      else:
        r=m-1
    return -1 
  
  def findRightIndex(nums, key):
    l = 0
    r = len(nums)-1
    while l<=r:
      m = (l+r)//2
      if nums[m] == key:
        if m == len(nums)-1 or (m < len(nums)-1 and nums[m+1] !=key):
          return m
        if nums[m+1] == key:
          l = m
      elif nums[m]<key:
        l=m+1
      else:
        r=m-1
    return -1

  l = 0 
  r = len(arr)-1 
  while l <= r:
    m = (l+r)//2
    if arr[m] == key:
      lt = findleftIndex(arr[:m+1], key)
      print(lt)
      if lt == -1:
        lt = m
      rt = findRightIndex(arr[m:], key)
      print(rt)
      if rt == -1:
        rt = m
      else:
        rt = m+rt
      return [lt,rt]
    elif arr[m] < key:
      l=m+1 
    else:
      r=m-1
  return [-1, -1]

print(binary_search_prob_4([4, 6, 6, 6, 9], 6))
print(binary_search_prob_4([1, 3, 8, 10, 15], 10))
print(binary_search_prob_4([1, 3, 8, 10, 15], 12))



def search_min_diff_element(arr, key):
  l = 0 
  r = len(arr)-1 
  if arr[0]>=key:
    return arr[0]
  if arr[-1]<=key:
    return arr[-1]
  while l+1<r:
    m = (l+r)//2
    if arr[m] == key:
      return m
    elif arr[m]<key:
      l=m
    else:
      r=m
  print("l="+ str(l) + ",r=" + str(r))
  if abs(arr[l]-key) < abs(arr[r]-key):
    return l
  else:
    return r


print(search_min_diff_element([4, 6, 10], 7))
print(search_min_diff_element([4, 6, 10], 4))
print(search_min_diff_element([1, 3, 8, 10, 15], 12))
print(search_min_diff_element([4, 6, 10], 17))


def find_max_in_bitonic_array(arr):
  l = 0 
  r = len(arr)-1
  while l<r:
    m = (l+r)//2
    if arr[m] > arr[m+1]:
      r = m 
    else:
      l = m+1 
  return arr[l]

print(find_max_in_bitonic_array([1, 3, 8, 12, 4, 2]))
print(find_max_in_bitonic_array([3, 8, 3, 1]))
print(find_max_in_bitonic_array([1, 3, 8, 12]))
print(find_max_in_bitonic_array([10, 9, 8]))

def find_key_in_bitonic_array(arr, key):

  def search_max_in_bitonic_array(nums):
    l = 0 
    r = len(nums)-1 
    while l<r:
      m = (l+r)//2
      if nums[m] > nums[m+1]:
        r = m 
      else:
        l = m+1
    return l 
  idx = search_max_in_bitonic_array(arr)
  if arr[idx] == key:
    return idx
  def binary_search(nums, key):
    l = 0 
    r = len(nums)-1 
    while l <= r:
      m = (l+r)//2
      if nums[m] == key:
        return m
      elif nums[m] < key:
        l = m+1
      else:
        r = m-1

    return -1

  l = binary_search(arr[:idx], key)
  if l != -1:
    return l
  return binary_search(arr[idx:], key)


def search_in_rotated_arr(arr, k):
  l = 0 
  r = len(arr)-1 
  while l<=r:
    m = (l+r)//2
    if arr[m] == k:
      return m
    elif arr[l] <= arr[m]: # left side is sorted
      if arr[l] <= k <= arr[m]:
        r = m-1
      else:
        l = m+1
    else:
      if arr[m] <= k <= arr[r]:
        l = m+1 
      else:
        r = m-1 
  return -1

import heapq
def k_largest_numbers(nums, k):
  minHeap = []
  for i in range(k):
    heapq.heappush(minHeap, nums[i])
  for i in range(k,len(nums)):
    if nums[i] > minHeap[0]:
      heapq.heappop(minHeap)
      heapq.heappush(minHeap, nums[i])

  return list(minHeap)

def k_smallest_number(nums, k):
  heapq.heapify(nums)
  result = []
  for i in range(k):
    result.append(heapq.heappop(nums))
  return result

print(k_smallest_number([1, 5, 12, 2, 11, 5], 3))
print(k_smallest_number([1, 5, 12, 2, 11, 5], 4))


print(k_largest_numbers([3, 1, 5, 12, 2, 11], 3))

class Point:
  
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def print_point(self):
    print("[" + str(self.x) + ", " + str(self.y) + "] ", end='')

import  heapq
def find_closest_points(points, k):
  result = []
  minDistance = []
  d = defaultdict(list)
  for p in points:
    distance = ((p.x)*(p.x)) + ((p.y)*(p.y))
    heapq.heappush(minDistance, distance)
    d[distance].append(p)
  while k>0:
    distance = heapq.heappop(minDistance)
    for i in d[distance]:
      result.append(i)
      k=k-1
      if k == 0:
        break

  for point in result:
    point.print_point()
  return result

find_closest_points([Point(1, 3), Point(3, 4), Point(2, -1)], 2)
print("\n")

def min_cost_rope(nums):
  heapq.heapify(nums)
  cost = 0 
  while len(nums)>=2:
    a = heapq.heappop(nums)
    b = heapq.heappop(nums)   
    temp = a+b
    cost = cost + temp 
    heapq.heappush(nums, temp)

  return cost 

print(min_cost_rope([1, 3, 11, 5]))
print(min_cost_rope([3, 4, 5, 6]))
print(min_cost_rope([1, 3, 11, 5, 2]))


def find_k_frequent_numbers(nums, target):
  d = defaultdict(int)
  for n in nums:
    d[n] +=1

  minheap = []
  for k,v in d.items():
    heapq.heappush(minheap, (v,k))
    if len(minheap) > target:
      heapq.heappop(minheap)

  result = []
  while len(minheap):
    result.append(heapq.heappop(minheap)[1])

  print(result)
  return result

find_k_frequent_numbers( [1, 3, 5, 12, 11, 12, 11], 2  )
find_k_frequent_numbers([5, 12, 11, 3, 11], 2)

def sort_character_by_frequency(s):
  d = defaultdict(int)
  minheap = []
  for c in s:
    d[c] += 1
  for k,v in d.items():
    heapq.heappush(minheap, (v,k))
  result = ""
  while len(minheap):
    v, k = heapq.heappop(minheap)
    for _ in range(v):
      result = k+result
  print(result)
  return result

print(sort_character_by_frequency("Programming"))
print(sort_character_by_frequency("abcbab"))


class KthLargestNumberInStream:
  def __init__(self, nums, k):
    # TODO: Write your code here
    self.k = k
    self.nums = nums
    self.minHeap = [] 
    for i in range(k):
      heapq.heappush(self.minHeap, nums[i])
    heapq.heapify(self.minHeap)

    for i in range(k, len(nums)):
      if nums[i] > self.minHeap[0]:
        heapq.heappop(self.minHeap)
        heapq.heappush(self.minHeap, nums[i])

  def add(self, num):
    if num > self.minHeap[0]:
        heapq.heappop(self.minHeap)
        heapq.heappush(self.minHeap, num)
    return self.minHeap[0]


kthLargestNumber = KthLargestNumberInStream([3, 1, 5, 12, 2, 11], 4)
print("4th largest number is: " + str(kthLargestNumber.add(6)))
print("4th largest number is: " + str(kthLargestNumber.add(13)))
print("4th largest number is: " + str(kthLargestNumber.add(4)))

from heapq import *
def find_closest_elements(arr, K, X):
  minHeap = [] 
  for i in range(len(arr)):
    heappush(minHeap, (abs(X-arr[i]), arr[i]))
  result = []
  for i in range(K):
    x,v = heappop(minHeap)
    result.append(v)
  return result

print("'K' closest numbers to 'X' are: " +
        str(find_closest_elements([5, 6, 7, 8, 9], 3, 7)))
print("'K' closest numbers to 'X' are: " +
      str(find_closest_elements([2, 4, 5, 6, 9], 3, 6)))
print("'K' closest numbers to 'X' are: " +
      str(find_closest_elements([2, 4, 5, 6, 9], 3, 10)))




def main():

  # initializing list
  li = [5, 7, 9, 1, 3]
  
  # using heapify to convert list into heap
  heapq.heapify(li)
  
  # printing created heap
  print ("The created heap is : ",end="")
  print (list(li))
  
  # using heappush() to push elements into heap
  # pushes 4
  heapq.heappush(li,4)
  
  # printing modified heap
  print ("The modified heap after push is : ",end="")
  print (list(li))
  
  # using heappop() to pop smallest element
  print ("The popped and smallest element is : ",end="")
  
  print (heapq.heappop(li))
  ind = heapq.index(4)
  
  print(heapq)  

  medianFinder = MedianOfAStream();
  medianFinder.insert_num(1)   
  medianFinder.insert_num(2)
  print(medianFinder.find_median())
  medianFinder.insert_num(3)
  print(medianFinder.find_median())

  medianFinder = MedianOfAStream();
  medianFinder.insert_num(0)   
  medianFinder.insert_num(0)
  print(medianFinder.find_median())


  root = TreeNode(12)
  root.left = TreeNode(7)
  root.right = TreeNode(1)
  root.left.left = TreeNode(9)
  root.right.left = TreeNode(10)
  root.right.right = TreeNode(5)
  root.right.left.left = TreeNode(20)
  root.right.left.right = TreeNode(17)
  print("Level order traversal: " + str(traverse(root)))
  print("Zigzag traversal: " + str(zigzagtraversal(root)))
  print("Average per level : " + str(find_level_averages(root)))
  print("height of tree: " + str(height_of_tree(root)))
  print(max_subtree(root))

  # root = TreeNode(12)
  # root.left = TreeNode(7)
  # root.right = TreeNode(1)
  # root.right.left = TreeNode(10)
  # root.right.right = TreeNode(5)
  # print("Tree Minimum Depth: " + str(find_minimum_depth(root)))
  # root.left.left = TreeNode(9)
  # root.right.left.left = TreeNode(11)
  # print("Tree Minimum Depth: " + str(find_minimum_depth(root)))

  # root = TreeNode(12)
  # root.left = TreeNode(7)
  # root.right = TreeNode(1)
  # root.left.left = TreeNode(9)
  # root.right.left = TreeNode(10)
  # root.right.right = TreeNode(5)
  # connect_level_order_siblings(root)

  # print("Level order traversal using 'next' pointer: ")
  # root.print_level_order()

  # root = TreeNode(12)
  # root.left = TreeNode(7)
  # root.right = TreeNode(1)
  # root.left.left = TreeNode(9)
  # root.right.left = TreeNode(10)
  # root.right.right = TreeNode(5)
  # root.left.left.left = TreeNode(3)
  # result = tree_right_view(root)
  # print("Tree right view: ")
  # for node in result:
  #   print(str(node.val) + " ", end='')

  # root = TreeNode(12)
  # root.left = TreeNode(7)
  # root.right = TreeNode(1)
  # root.left.left = TreeNode(4)
  # root.right.left = TreeNode(10)
  # root.right.right = TreeNode(5)
  # sum = 23
  # print("Tree paths with sum " + str(sum) +
  #       ": " + str(find_paths(root, sum)))
  
  # root = TreeNode(1)
  # root.left = TreeNode(0)
  # root.right = TreeNode(1)
  # root.left.left = TreeNode(1)
  # root.right.left = TreeNode(6)
  # root.right.right = TreeNode(5)
  # print("Total Sum of Path Numbers: " + str(find_sum_of_path_numbers(root)))

  # root = TreeNode(1)
  # root.left = TreeNode(0)
  # root.right = TreeNode(1)
  # root.left.left = TreeNode(1)
  # root.right.left = TreeNode(6)
  # root.right.right = TreeNode(5)

  # print("Tree has path sequence: " + str(find_path(root, [1, 0, 7])))
  # print("Tree has path sequence: " + str(find_path(root, [1, 1, 6])))

  # root = TreeNode(12)
  # root.left = TreeNode(7)
  # root.right = TreeNode(1)
  # root.left.left = TreeNode(4)
  # root.right.left = TreeNode(10)
  # root.right.right = TreeNode(5)
  # print("Tree has paths: " + str(count_paths(root, 11)))


main()