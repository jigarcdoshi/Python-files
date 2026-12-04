import unittest

def nextGreater3(num):
    res = None
    if not num:
        return res
    # convert num in to list of numbers
    num = list(str(num))
    k = -1
    j = len(num)-1
    while j >= 0:
        i = j-1
        # find the position of max elemnt from right
        if num[i] < num[j]:
            j = len(num)-1
            while j >= i:
                if num[j] > num[i]:
                    num[i], num[j] = num[j], num[i]
                    num = num[:i+1]+sorted(num[i+1:])
                    print(num)
                    return int("".join(num))
                j=j-1
        else:
            j=j-1
            if j == 0:  # if all elements are in descending order, there cannot be any bigger number 
                return -1
     
class TestSolution(unittest.TestCase):
    def test_nextGreater3(self):
        inputs = [17639, 17396, 17963, 19763, 2147483647]
        expectedresults = [17693,17639, 19367, 31679, 0]
        for i, inp in enumerate(inputs):
            result = nextGreater3(inp)
            self.assertEqual(result, expectedresults[i])


if __name__ == '__main__': unittest.main()