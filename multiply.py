class Solution(object):
    def multiply(self, num1, num2):
        multiplier = 1
        sum = 0
        if len(num1) > len(num2):
            num1, num2 = num2, num1
        num3 = [(t,v) for i,t in enumerate(num1[::-1]) for j,v in enumerate(num2[::-1]) ]
        m=0
        for j in range(0,len(num1)):
            secondmultiplier = 1
            for i in range(0,len(num2)):
                s = num3[m]
                sum  = sum + (ord(s[0])-ord('0'))*multiplier * (ord(s[1])-ord('0'))*secondmultiplier
                secondmultiplier=secondmultiplier*10
                m=m+1
            multiplier=multiplier*10  
        return str(sum)

sol = Solution()
print(sol.multiply("23", "56"))


# num1 = "123456789"
# for i, v in enumerate(num1[::-1]):
#     print(ord(v)-ord('0'))


#"123"
# X "456"
#---------
# 
