nums = [1,3,2]   #---> 17369
# 1,5,2 --> 2,1,5
j = len(nums)-1
k = -1

while j > 0:
    i=j-1
    if nums[i] < nums[j]:
        k=i
        break
    i=i-1
    j=j-1
if k == -1:
    print (sorted(nums))    
j = len(nums)-1 
while j > k:
    if nums[j] > nums[k]:
        nums[k], nums[j] = nums[j], nums[k]
        break
    j=j-1
nums = nums[:k+1] + sorted(nums[k+1:])
print(nums)


 
