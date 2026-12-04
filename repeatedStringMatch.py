class Solution(object):
    def repeatedStringMatch(self, A, B):
        if len(B) < len(A):
            if A.find(B) == -1 and (A+A).find(B) == -1:
                return -1
            else:
                if A.find(B) == -1:
                    return 2
                else:
                    return 1
        alen= len(A)
        blen = len(B)
        count = 1
        origA = A
        while alen <= 3*blen:
            if A.find(B) == -1:
                A = A+origA
                count+=1
                alen = len(A)
            else:
                return count
        return -1

sol = Solution()
print(sol.repeatedStringMatch("abcbc", "cabcbca"))

        
                 