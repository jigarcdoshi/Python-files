class Solution(object):
    def searchRange(self, nums, target):
        low = 0
        high = len(nums)+1
        startindex = endindex = -1 
        while low <= high:
            mid = (low+high)//2     
            if nums[mid] == target:
                leftlow = 0
                lefthigh = mid
                startindex = mid
                while leftlow <= lefthigh:
                    leftmid = (leftlow+lefthigh)//2
                    if nums[leftmid] == target:
                        startindex = min(startindex, leftmid)
                        lefthigh = leftmid-1
                    else:
                        leftlow = leftmid+1
                rightlow = mid
                righthigh = len(nums)-1
                endindex = mid
                while rightlow <= righthigh:
                    rightmid = (rightlow+righthigh)//2
                    if nums[rightmid] == target:
                        endindex = max(endindex, rightmid)
                        rightlow = rightmid+1
                    else:
                        righthigh = rightmid-1
                return [startindex, endindex]
            if nums[mid] < target:
                low = mid+1
            elif nums[mid] > target:
                high = mid-1
        return [startindex, endindex]

sol = Solution()
print(sol.searchRange([5,7,7,7,7,8,8,8,8,8,9,10], 8))