from collections import defaultdict
from collections import Counter
import bisect 
class Solution(object):
    def getHint(self, secret, guess):
        cnt, common = 0, set(secret)&set(guess)
        for c in common:
            cnt += min(secret.count(c),guess.count(c))
        b = sum([secret[i]==guess[i] for i in range(len(guess))])
        return str(b) + 'A'  +str(cnt-b) + 'B'

    def topKFrequent(self, nums, k):
        d=Counter(nums)
        res=[]
        for i in d.keys():
            res.append((i, d[i]))

        for i in range(len(res)-1):
            for j in range(i,len(res)):
                if res[i][1] < res[j][1]:
                    res[i], res[j] = res[j], res[i]
        i = 0
        output = []
        while i < k:
            output.append(res[i][0])
            i+=1
        return output


    def intersection(self, nums1, nums2):
        d1 = Counter(nums1)
        d2 = Counter(nums2)
        result = []
        for i in d2.keys():
            if i in d1:
                j = min(d1[i], d2[i])
                for k in range(j):
                    result.append(i)
        return sorted(result)

    def findRadius(self, houses, heaters):
        for house in houses:
            i = bisect.bisect(heaters, house)

        n = max(max(houses), max(heaters))
        houses1 = [0]*n
        for i in range(len(houses)):
            houses1[houses[i]-1] = houses[i]
        houses = houses1
        for i in heaters:
            houses[i-1] = 0
        radius = 0
        while True:
            for h in heaters:
                pos = h-1
                if pos-radius >= 0 and houses[pos-radius]:
                    houses[pos-radius] = 0
                if pos+radius < len(houses) and houses[pos+radius]:
                    houses[pos+radius] = 0
            if sum(houses) == 0:
                return radius  
            radius+=1    
                




sol = Solution()
# sol.getHint("1123", "0111")
# print(sol.topKFrequent([1,2,2,2,2,3,3,3,4,4], 3))
# print(sol.intersection(nums1 = [4,9,5], nums2 = [9,4,9,8,4]))
# print(sol.findRadius([1,2,3],[2]))
print(sol.findRadius([1,5],[1, 2, 3, 4]))