# temp = ["a", "b", "c"]
# i = "("
# if i in ["{", "(", "["]:
#     print(temp.pop(len(temp)-1))
#     print(temp.pop(len(temp)-1))
#     print(temp.pop(len(temp)-1))

# matchOpening = { "}" : "{", ")" : "(", "]" : "["}
# i = "}"
# print(matchOpening[i])


class Solution(object):
    def isValid(self, s):
        temp=[]
        matchbrackets = { "{" : "}",
                          "(" : ")",
                          "[" : "]"}
        for c in s:
            if matchbrackets.get(c):
                temp.append(matchbrackets[c])
            else:
                if len(temp) == 0 or temp.pop() != c:
                    return False
        return (len(temp) == 0)


sol = Solution()
# print(sol.isValid("(){}[]"))
print(sol.isValid("()"))
# print(sol.isValid(""))
# print(sol.isValid("(]"))
# print(sol.isValid("("))
# print(sol.isValid(")"))
