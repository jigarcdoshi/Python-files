print("hello world !")
 
# Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.

# You may assume that each input would have exactly one solution, and you may not use the same element twice.

# Return the answer in any order.
 
# Examples:

# Input: nums = [2,7,11,15], target = 9

# Output: [0,1]

# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
 
# Input: nums = [3,2,4], target = 6

# Output: [1,2]

# Explanation: Because nums[1] + nums[2] == 6, we return [1, 2].
 
# Input: nums = [3,3, 6], target = 9

# Output: [0,2], [1,2]

# Explanation: Because nums[0] + nums[1] == 6, we return [0, 1].
 
from collections import defaultdict

def twoSum(nums, target): 
    if not nums: 
        return []    

    d = defaultdict(int)

    for index, value in enumerate(nums): 
        if target-value in d: 
            return [d[target-value], index]
        d[value] = index
        print(d)

    return []

# nums = [2,7,11,15]
# target = 9

nums = [3,2,4]
target = 6
print( twoSum(nums, target) )