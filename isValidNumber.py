import unittest

class Solution(object):
    def isNumber(self, s):
        s = s.strip()
        exponent = False
        decimal = False 
        sign = False
        for i,v in enumerate(s):
            if (i == 0 or i == len(s)-1) and v in ['e']:
                return False
            if i == len(s)-1 and v in ['+', '-', '.']:
                return False
            if v.isdigit():
                continue
            if v.isalpha() and v != 'e':
                return False
            if v == 'e':
                if exponent:
                    return False
                else:
                    exponent = True
            if v == '.':
                if decimal or exponent:
                    return False
                else:
                    decimal = True    
            if v == '+' or v == '-':
                if sign:
                    return False
                sign = True
        return True

class TestSolution(unittest.TestCase):
    def test_solution(self):
        inputs = ["0", " 0.1 ","abc","1 a","2e10"," -90e3   "," 1e", "e3"," 6e-1", " 99e2.5 ", "53.5e93", " --6 ", "-+3", "95a54e53",".1"]
        results = [True, True,  False, False, True, True, False, False, True, False, True, False, False, False, True  ]
        sol = Solution()
        for i, inp in enumerate(inputs):
            res = sol.isNumber(inp)
            print(inp, res)
            self.assertEqual(res, results[i])
        
if __name__ == "__main__":unittest.main()
