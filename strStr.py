# class Solution(object):
#     def strStr(self, haystack, needle):
#         print(len(haystack), len(needle))
#         if not len(needle):
#             return 0
#         if len(needle) > len(haystack):
#             return -1
#         if len(needle) == len(haystack):
#             if needle == haystack:
#                 return 0
#             else:
#                 return -1

#         for i in range(0, len(haystack) - (len(needle)-1)):
#             j = 0
#             while i < len(haystack) and j < len(needle) and haystack[i] == needle[j]:
#                 j=j+1
#                 i=i+1
#             if j == len(needle):
#                 return i - len(needle)
#             i=i+1
#         return -1



# sol = Solution()

# print(sol.strStr(haystack, needle))
# print(sol.strStr("mississippi", "pi"))

# haystack = "hello"
# needle = "lo"
# m = len(haystack)
# n = len(needle)
# if not n:
#     return 0
# for i in range(m):
#     if i <= m-k and haystack[i:i+n] == needle:
#         return i
# else:
#     return -1

# needle = "ik"

# # for i in range(len(haystack)):
# print( [ haystack[k]==needle[j] for j in range(0, len(needle)) for k in range(0, len(haystack)) ] )
        
for i in range(0,-1):
    print (i)

dividend = -2147483648
print(bin(-1))

divisor = 100
print(bin(divisor))
divisor >>= 1
print(bin(divisor))
print( divisor )


dividend = 10
divisor = 3

# Bad test case -2147483648/-1 == 2147483648
if dividend == -2147483648 and divisor == -1:
    print(2147483647)

res = 0
multiplier = 1
div = abs(dividend)
divr = abs(divisor)

if div < divr:
    print(0)

# Find max multiplier
while div >= (divr << 1):
    divr = divr << 1
    multiplier = multiplier << 1

# Reduce multiplier checking if valid
while multiplier >= 1 and div > 0:
    if div - divr >= 0:
        div -= divr
        res += multiplier
    divr = divr >> 1
    multiplier = multiplier >> 1
    

# Negative
if bool(dividend < 0) ^ bool(divisor < 0):
    print(0-res)
print (res)