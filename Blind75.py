
from collections import defaultdict

def twoSum(nums, target):
  d = defaultdict(int)
  result = []
  for i, v in enumerate(nums):
    k = target-v
    if k in d:
      result.append([i,d[k]])
    d[v] = i

  return result

print(twoSum([13,7,13, 7],20))

def maxProfit(prices):
  max_profit = 0 
  buy_price = float("inf")
  for i in prices:
    buy_price = min(buy_price, i)
    max_profit = max(max_profit, i-buy_price)
  return max_profit
print(maxProfit([7,1,5,3,6,4]))

def containsDuplicateIII(nums, k, t):
  l = 0 
  r = k
  def diffOfT(arr):
    arr = sorted(arr)
    if abs(arr[1]-arr[0])<=t:
      return True
    else:
      return False

  while r <= len(nums):
    if diffOfT(nums[l:r]):
      return True
    l+=1 
    r+=1 
  return False


# [1,2,3,4]
# [1,1,2,6]
# [ 24,12,4,1]
# [1,1,2,6 ]
# [24,12,4,1]

def productOfArrayExceptSelf(nums):
  left = [0]*len(nums)
  right = [0]*len(nums)
  left[0] = 1

  for i in range(1, len(nums)):
      left[i] = nums[i-1]*left[i-1]
  
  print( left )
  for j in range(len(nums)-1, -1, -1):
    if j == len(nums)-1:
      right[j] = 1
    else:
      right[j] = right[j+1]*nums[j+1]
    
  print(right)
  result = []
  for i in range(len(nums)):
    result.append(left[i]*right[i])
  print(result)
  return result

productOfArrayExceptSelf([1,2,3,4])
productOfArrayExceptSelf([-1,1,0,-3,3])

def maximumSubArraySum(nums):
  max_sum = nums[0]
  sum_so_far  = nums[0] 

  for i in range(1,len(nums)):
    sum_so_far = max(sum_so_far+nums[i], nums[i])
    max_sum = max(max_sum, sum_so_far)
  return max_sum

maximumSubArraySum([-2,1,-3,4,-1,2,1,-5,4])

def maxProductSubArray(nums):
  dp=[1]*len(nums)
  dp2=[1]*len(nums)
  if nums[0] > 0:
    dp[0] = nums[0]
  max_so_far = 0 
  dp2[0] = nums[0]
  for i in range(1,len(nums)):
    if nums[i] == 0:
      dp2[i] = 0
      dp[i] = 0
    if nums[i] > 0: 
      dp[i] = nums[i]*dp[i-1] if dp[i-1] else nums[i]
    dp2[i] = nums[i]*dp2[i-1] if dp2[i-1] else nums[i]
    max_so_far = max(max_so_far, dp[i], dp2[i])

  return max_so_far

maxProductSubArray([2,3,-2, 4, -2])
maxProductSubArray([2,3,-2, 0, 38])


def minimumInSortedArray(nums):
  l = 0 
  r = len(nums)-1 

  while l+1 < r:
    mid = (l+r)//2
    if nums[mid] > nums[r]:
      l = mid
    else:
      r = mid
  if nums[l]>nums[r]:
    return nums[r]
  else:
    return nums[l]

print(minimumInSortedArray([4,0,1]))


def numberOfPossibleTriangles(nums):
  result = [] 

  def dfs(curr_points, i):
    if len(curr_points) == 3:
      a, b, c, = curr_points
      print(curr_points)
      if a+b > c and a+c > b and b+c > a:
        result.append(curr_points)
      return 
    else:
      for j in range(i+1, len(nums)):
        dfs(curr_points+[nums[j]], j)
    
  
  for i in range(len(nums)-3+1): 
    dfs([nums[i]], i)

  print(result)
  return result

arr = [4, 6, 3, 7]
numberOfPossibleTriangles(arr)
 
# [2,7,9,6,5]

import heapq
def leadersInArray(nums):
 
  count = 0
  max_so_far = float("-inf")

  for i in range(len(nums)-1, -1, -1 ):
   if nums[i] > max_so_far:
     max_so_far = nums[i]
     count+=1 
  
  return count



def minimumDistancebetweenXY(arr, x, y):
  d = defaultdict(int)
  d[x] = -1 
  d[y] = -1 

  min_distance = float("inf")
  for i,v in enumerate(arr):
    if v in d: 
      d[v] = i 
    if d[x] != -1 and d[y]!=-1:
      min_distance = min(min_distance, abs(d[y]-d[x]))
  
  return min_distance

print(minimumDistancebetweenXY([3, 5, 4, 2, 6, 3, 0, 0, 5, 4, 8, 3], 6, 3))

class Solution(object):
  max_path_sum = 0 
  def maxPathSum(self, root):
    if not root:
      return None 
    self.maxPath(root)
    return self.max_path_sum

  def maxPath(self, node):
    if not node:
      return 0 
    leftSubTree = max(0, self.maxPath(node.left))
    rightSubTree = max(0, self.maxPath(node.right))
    self.max_path_sum = max(self.max_path_sum, node.val+leftSubTree+rightSubTree)
    return max(leftSubTree, rightSubTree)+node.val

  