nums = [1,1,2,2,2,3,3,3,4]
# ans = set()

# for i in nums:
#     ans.add(i)

# print(list(ans))
if not nums:
    return
slow = fast = 0
while fast <= len(nums)-1:
    if nums[fast]!=nums[slow]:
        nums[slow+1]=nums[fast]
        slow=slow+1
    fast=fast+1

print(slow+1)        