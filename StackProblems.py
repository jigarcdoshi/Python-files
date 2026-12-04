from collections import deque

class Solution(object):
    def simplifyPath(self, path):
        tokens = path.split("/")
        print(tokens)
        output = []
        d = deque()
        for i in tokens:
            if i == "":
                continue
            elif i == ".":
                continue
            elif i == "..":
                if len(d) > 2:
                    d.pop()
                    d.pop()
                else:
                    d = deque()
            else:
                d.append("/")
                d.append(i)
        if not len(d):
            return "/"
        while d:
            output.append(d.popleft())
        return ("".join(output))

    def scoreOfParentheses(self, S):
        d = []
        for i in S:
            if i == "(":
                d.append(i)
            elif i == ")":
                sum_ = 0
                st = d.pop()
                while st != "(":
                    sum_+= st
                    st = d.pop()
                d.append(max(2*sum_, 1))
        return sum(d)

    def findReplaceString(self, S, indexes, sources, targets):
        output = ""
        idx = 0
        d={}
        for i,v in enumerate(indexes):
            d[v]= (sources[i], targets[i])
        i = 0
        li = len(indexes)
        while i < len(S):
            if i in d:
                source, target = d[i]
                l = len(source)
                if S[i:i+l] == source:
                    output += target
                    i += l
                else:
                    output += S[i]
                    i+=1
            else:
                output += S[i]
                i+=1
        return output

    def validPalindrome(self, s):
        l = len(s)   
        i = 0
        while i < l:
            temp = s[0:i]+s[i+1:]
            if temp == temp[::-1]:
                return True
            i+=1
        return False

sol = Solution()
print(sol.simplifyPath("/a//b////c/d//././/.."))
print(sol.scoreOfParentheses("(()(()))"))
print(sol.findReplaceString(S = "abcd", indexes = [0,2], sources = ["ab","ec"], targets = ["eee","ffff"]))
print(sol.findReplaceString("vmokgggqzp", [3,5,1], ["kg","ggq","mo"], ["s","so","bfr"]))
print(sol.validPalindrome("abca"))
print(sol.validPalindrome("abbca"))
print(sol.validPalindrome("abcba"))
print(sol.validPalindrome("abcd"))

