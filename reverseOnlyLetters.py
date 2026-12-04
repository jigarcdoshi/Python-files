class Solution:
    def reverseOnlyLetters(self, S:str) -> str:
        print(S)
        S = [i for i in S]
        print(S)
        i,j = 0,len(S)-1
        while j > i:
            if ord(S[i]) < 65 or (ord(S[i]) > 90 and ord(S[i]) < 97):
                i += 1
            elif ord(S[j]) < 65 or (ord(S[j]) > 90 and ord(S[j]) < 97):
                j -= 1
            else:
                S[i],S[j] = S[j],S[i]
                i += 1
                j -= 1
        return "".join(S)

       
sol = Solution()
print(sol.reverseOnlyLetters("Test1ng-Leet=code-Q!"))
print(sol.reverseOnlyLetters("a-bc-def-ghij"))


                 

