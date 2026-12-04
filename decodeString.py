import unittest
class Solution(object):
    def decodeString(self, s):
        stack = []
        curr = ""
        num = 0
        for i in s:
            if i.isdigit():
                num = num*10 + int(i)
            elif i.isalpha():
                curr+=i
            elif i == "[":
                stack.append((num, curr))
                curr = ""
                num = 0
            else:  # its a "]"
                count, old_curr = stack.pop()
                temp = ""
                for i in range(count):
                    temp = curr+temp
                old_curr = old_curr+temp
                curr = old_curr
                   
        print(curr)
        return "".join(curr)
    
    
class TestSolution(unittest.TestCase):
    def test_decodeString(self):
        inputs = ["3[a]2[bc]", "3[a2[c]]", "2[abc]3[cd]ef"] 
        results = ["aaabcbc", "accaccacc", "abcabccdcdcdef"] 
        sol = Solution()        
        for i, inp in enumerate(inputs):
            res = sol.decodeString(inp)
            print(res)
            self.assertEqual(res, results[i])

if __name__ == '__main__': unittest.main()