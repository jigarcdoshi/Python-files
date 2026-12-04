class Solution(object):
    def groupAnagrams(self, strs):
        res = []
        d = {}
        for s in strs:
            temp = ''.join(sorted(s))
            if temp in d:
                d[temp].append(s)
            else:
                d[temp] = [s]

        for keys, val in d.items():
            print(keys)
            res.append(val)

        return res

sol = Solution()
print(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


d= {}
d[str(sorted("CAB"))] = ["CAD"]
d[str(sorted("ABC"))].append("XYZ")



x=0.00001
n=2147483647
#------------------------------------------------------------------------------------------
result = 1
k=abs(n)
while k:
    if k & 1: result *= x  ## k%2 == 1
    x *= x
    k=k >> 1 #k/2  

if n > 0: 
    return result
else:
    return 1/result
