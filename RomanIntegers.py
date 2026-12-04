
num = 1994
str = ""

romanstoint = {"M":1000, "CM":900, "D":500, "CD":400, 
              "C":100, "XC":90, "L":50, "XL":40, 
              "X":10, "IX":9, "V":5, "IV":4, "I":1 }
while num>0:
    for letter in romanstoint:
        if num>=romanstoint[letter]:
            str=str+letter
            num=num-romanstoint[letter]
            break

print(str)



class Solution:
    def romanstoint(self, s: str) -> int:
        romanMap = {"M":1000, "D":500, "C":100, "L":50, 
                    "X":10, "V":5, "I":1 }
        num = 0
        prev_num = []

        for i, letter in enumerate(s):
            current = romanMap[letter]
            prev_num.append(current)

            num = num+current
            if prev_num[i-1] < current:
               num = num-2*prev_num[i-1]
        return num  

sol = Solution()
print(sol.romanstoint("MCD"))
