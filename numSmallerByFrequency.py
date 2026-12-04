from collections import Counter
class Solution(object):
    def numSmallerByFrequency(self, queries, words):
        arr1 = []
        arr2 = []
        for q in queries:
            l = sorted(list(q))
            c = Counter(l)
            arr1.append(c[l[0]])
        for w in words:
            l = sorted(list(w))
            c = Counter(l)
            arr2.append(c[l[0]])
        arr3 = []
        for i in arr1:
            count=0
            for j in arr2: 
                if i < j:
                    count+=1
            if count:
                arr3.append(count)
        
        return arr3


sol = Solution()
sol.numSmallerByFrequency( queries = ["bbb","cc"], words = ["a","aa","aaa","aaaa"])