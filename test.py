
import time
import numpy as np
print("Running sum" )

customers = [("John", 240000),("Alice", 120000),("Ann", 1100000),("Zach", 44000)]

whale = [x for x,y in customers if y>100000]
print(whale)

print((lambda x: x+3)(3))

employees = {'Alice' : 100000,
 'Bob' : 99817,
 'Carol' : 122908,
 'Frank' : 88123,
 'Eve' : 93121}
 
text = '''
Call me Ishmael. Some years ago - never mind how long precisely - having
little or no money in my purse, and nothing particular to interest me
on shore, I thought I would sail about a little and see the watery part
of the world. It is a way I have of driving off the spleen, and regulating
the circulation. - Moby Dick'''


print([[x for x in line.split() if len(x)>3] for line in text.split('\n')])

# print([line.strip() for line in open("canMakePaliQueries.py")])

txt = ['lambda functions are anonymous functions.',
 'anonymous functions dont have a name.',
 'functions are objects in Python.']
print([("anonymous" in line, line) for line in txt])
print("---------------------------------------------")
print(list(map(lambda s: ('True', s) if 'anonymous' in s else ("False", s), txt)))

print("----------------------------------------------------------------")
txt = ['lambda functions are anonymous functions.',
 'anonymous functions dont have a name.',
 'functions are objects in Python.']

print( [ ("anonynous" in line ,line ) for line in txt ])

func = lambda s: (True, s) if 'anonymous' in s  else (False, s) 
print(list(map( func, txt)))



letters_amazon = '''
We spent several years building our own database engine,
Amazon Aurora, a fully-managed MySQL and PostgreSQL-compatible
service with the same or better durability and availability as
the commercial engines, but at one-tenth of the cost. We were
not surprised when this worked.
'''


# print([line for line in letters_amazon.split('\n')])
print( [ line.find('SQL') for line in letters_amazon.split('\n') ])
# finder = lambda line, word: line[line.find(word)-18:line.find(word)+18] if word in line else -1
finder = lambda line,word: line[line.find(word)-18 : line.find(word)+18] if word in line else -1  
print( finder(letters_amazon, 'SQL'))




price = [[9.9, 9.8, 9.8, 9.4, 9.5, 9.7],
 [9.5, 9.4, 9.4, 9.3, 9.2, 9.1],
 [8.4, 7.9, 7.9, 8.1, 8.0, 8.0],
 [7.1, 5.9, 4.8, 4.8, 4.7, 3.9]]


print([l[::2] for l in price])

visitors = ['Firefox', 'corrupted', 'Chrome', 'corrupted',
 'Safari', 'corrupted', 'Safari', 'corrupted',
 'Chrome', 'corrupted', 'Firefox', 'corrupted']

visitors[1::2] = visitors[0::2]
print(visitors)



## Data
cardiac_cycle = [62, 60, 62, 64, 68, 77, 80, 76, 71, 66, 61, 60, 62]
## One-Liner
expected_cycles = cardiac_cycle[1:-2] * 10
## Result


companies = {
 'CoolCompany' : {'Alice' : 33, 'Bob' : 28, 'Frank' : 29},
 'CheapCompany' : {'Ann' : 4, 'Lee' : 9, 'Chrisi' : 7},
 'SosoCompany' : {'Esther' : 38, 'Cole' : 8, 'Paris' : 18}}

print( [ [(x,y) for y in companies[x].values() ] for x in companies] )
print([x for x in companies if any(y<9 for y in companies[x].values()) ])

column_names = ['name', 'salary', 'job']
db_rows = [('Alice', 180000, 'data scientist'),
('Bob', 99000, 'mid-level manager'),
('Frank', 87000, 'CEO')]

print([dict(zip(column_names, record)) for record in db_rows])

# Creating a 1D array from a list
a = np.array([1, 2, 3])
print(a)


alice = [99, 101, 103]
bob = [110, 108, 105]
tim = [90, 88, 85]
salaries = np.array([alice, bob, tim])
taxation = np.array(
[[0.2, 0.25, 0.22],
 [0.4, 0.5, 0.5],
 [0.1, 0.2, 0.1]])


print(salaries - salaries*taxation)
print(np.max(salaries - salaries*taxation))


a = np.array([
    [0, 1, 2, 3],
    [4, 5, 6, 7],
    [8, 9, 10, 11],
    [12, 13, 14, 15]])

print(a[:, 2])
print(a[1, ::2])
#[4,6]
print(a[:, ::-1])


## Data: yearly salary in ($1000) [2025, 2026, 2027]
dataScientist = [130, 132, 137]
productManager = [127, 140, 145]
designer = [118, 118, 127]
softwareEngineer = [129, 131, 137]

emp = np.array([dataScientist, productManager, designer, softwareEngineer])
print(emp[0, ::2]*1.1)




class Solution(object):
    def runningSum(self, nums):
        if not len(nums):
            return 0
        res = []
        res.append(nums[0])
        for i in range(1,len(nums)):
            res.append(res[i-1]+nums[i])
        return res

    def sumOddLengthSubarrays(self, arr):
        l = len(arr)
        j = l
        if not l%2:
            j = l-1;
        res = 0
        print(j)
        start = time.time()
        for i in range(1,j+1, 2):
            for k in range(l+1):
                if k+i<l+1:
                    print(arr[k:k+i])
                    res+=sum(arr[k:k+i])
                # if len(arr[k:k+i]) == i:
        end = time.time()
        print(f"Runtime= {end-start}")            
        return res

    def monotoneArray(self, a):
        if len(a) == 1:
            return True
        prevtone = None
        for j in range(1,len(a)):
            check = a[j]-a[j-1] 
            if not check:
                continue
            if check and not prevtone:
                prevtone = 1 if (check > 0) else -1
            if check > 0 and prevtone == -1:
                return False 
            if check < 0 and prevtone == 1:
                return False
        return True



# sol = Solution()
# # sol.runningSum([13,42,63,84,5])
# # print(sol.sumOddLengthSubarrays([1,4,2,5,3]))
# # print(sol.sumOddLengthSubarrays([1,2]))
# print(sol.monotoneArray([1,2,2,3]))
# print(sol.monotoneArray([6,5,4,4]))
# print(sol.monotoneArray([1,3,2]))
# print(sol.monotoneArray([2,2,2,1,4,5]))



