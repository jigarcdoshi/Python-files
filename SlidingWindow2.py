from calendar import c
from collections import defaultdict, deque
from sqlite3 import Cursor


def lengthOfLongestSubstring(s):
    L = len(s)
    startidx = 0 
    endidx = 0
    longest = 0 
    d = defaultdict(int)
    while endidx < L:
        if s[endidx] not in d:
            d[s[endidx]] = endidx
            longest = max(longest, len(d))
            endidx+=1
        else:
            d.pop(s[startidx])
            startidx+=1 
    return longest

print(lengthOfLongestSubstring("abba"))
print(lengthOfLongestSubstring("bbb"))
print(lengthOfLongestSubstring("pwwkew"))
        

def findSubstring(s, words):
    d = {}
    for word in words: 
        if word in d: 
            d[word]["count"] += 1 
        else: 
            d[word]["count"] = 1
        d[word]["visited"] = False 

    L = len(s)
    w = len(words[0]) * len(words)
    wordlen = len(words[0])
    result = []
    for i in range(0, L-w):
        for word in d:
            d[word]['visited'] = 0
            
        indexes = [ len(word)*count+i  for count, word in enumerate(words) ]
        for ii in indexes: 
            curr_word = s[ii:ii+wordlen]
            if curr_word in d and d[curr_word]["visited"] < d[curr_word]["count"]: 
                d[curr_word]["visited"] +=1 
            checks = [d[word]["count"] == d[word]["visited"] for word in d]
            if all(checks):
                result.append(i)



def minSumOfLength(arr, target):
    
    def minwindow(arr, target):
        startIdx = 0 
        endIdx = 0 
        currSum = 0
        minLength = float("inf")
        found = False
        for endIdx in range(len(arr)):
            currSum = currSum+arr[endIdx]
            while currSum > target: 
                currSum = currSum - arr[startIdx]
                startIdx+=1
            if currSum == target:
                minLength = min(minLength, endIdx-startIdx+1 )
                found = True

        if found:            
            return minLength, True
        else:
            return -1, False

    foundleft = False
    foundright = False
    minlength = len(arr)+1
    for i in range(1,len(arr)):
        left = arr[:i]
        leftsplit, foundleft = minwindow(left, target)
        if foundleft:
            right = arr[i:]
            rightsplit, foundright = minwindow(right, target)
        if foundleft and foundright:
            minlength = min(minlength, leftsplit+rightsplit)
    
    return minlength if minlength < len(arr)+1 else -1
 
print(minSumOfLength([3,2,2,4,3], 4))


def maxFrequency(nums, k):

    nums = sorted(nums)
    d = {}
    for i, v  in enumerate(nums):
        s = i-1
        counter = k
        d[v] = 1
        while s >= 0: 
            if nums[i]-nums[s] <= counter: 
                counter = counter - (nums[i]- nums[s])
                d[v] += 1
            else:
                break
            s=s-1
    print(d)

    for v in sorted(d.values(), reverse=True):
        return v

    # sorted_dict = sorted(d.items(), key=lambda x:x[1], reverse=True)
    # for k,v in sorted_dict: 
    #     print(k, v)

print(maxFrequency(nums = [1,4,8,13], k = 5))
        


def getAverage(nums, k):
 
    result = []
    prefixSum = []
    sum = 0
    for i in nums:
        sum += i
        prefixSum.append(sum)

    print(prefixSum)

    for i, v in enumerate(nums):
        s1 = i - k
        s2 = i + k
        if s1 >=0 and s2 < len(nums):
            result.append((prefixSum[s2]- prefixSum[s1])//(s2-s1+1))   
        else:
            result.append(-1)
    
    print(result)

    return result

getAverage(nums = [7,4,3,9,1,8,5,2,6], k = 3)    
