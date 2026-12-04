class Solution(object):
    def search(self, nums, target):
        res = -1
        if not nums:
            return res
        low, high = 0, len(nums)-1
        while low <= high:
            mid = (low+high)//2
            if nums[mid] == target:
                    return mid
            if nums[low] <= nums[mid]:  # left half of whatever the pivot was
                if nums[low] <= target <= nums[mid]: # if left half is sorted i.e. low < mid and target is between that 2
                    high = mid-1 
                else:
                    low = mid+1
            else:  #go to the right of pivot 
                if nums[mid] <= target <= nums[high]:  # if right half is sorted and target is between that 2 
                    low = mid+1 
                else:
                    high = mid-1 
        return res





sol = Solution()
print(sol.search([1,3], 3 ))
print(sol.search([5,1,3], 3 ))
print(sol.search([4,5,6,7,0,1,2], 0 ))
print(sol.search([4,5,6,7,0,1,2], 8 ))


# class Solution:
#     def search(self, nums: List[int], target: int) -> int:
#         low, high = 0, len(nums) - 1
#         while low <= high:
#             mid = low + (high - low) // 2
#             if nums[mid] == target:
#                 return mid
            
#             # Now for the interesting part..
#             # If the left half is sorted and target
#             # lies in the left half, go dig into that
#             # side. Otherwise, just go right.
#             elif nums[low] <= nums[mid]:
#                 if nums[low] <= target <= nums[mid]:
#                     high = mid - 1
#                 else:
#                     low = mid + 1
                    
#             # Else if the right half is sorted and target
#             # lies in the right half, go dig into that
#             # side. Otherwise, just go left.
#             else: # nums[mid] <= nums[high]
#                 if nums[mid] <= target <= nums[high]:
#                     low = mid + 1
#                 else:
#                     high = mid - 1
#         return -1