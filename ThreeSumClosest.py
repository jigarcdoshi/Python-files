nums = [-1, 2, 1, -4]
target = 1
closest_sum = 0XFFFFFF 
nums.sort()
#nums= [-4, -1, 1, 2 ]

for i in range(nums):
    if i == 0 or nums[i] != nums[i-1]:
        j,k = i+1,len(nums)-1
        while j < k:
            curr_sum = nums[i] + nums[j] + nums[k]
            if abs(curr_sum - target) < abs(closest_sum-target):
                closest_sum = curr_sum
            if curr_sum < target:
                j += 1
            else:
                k -= 1
print(closest_sum)

