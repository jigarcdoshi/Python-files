currstr = "ABA"
result = []
def dfs(combination):
    if len(combination) == len(currstr):
        result.append(combination)
        return
    else:
        for i in range(0, len(currstr)):
            if currstr[i] not in combination:
                dfs(combination+[currstr[i]])

dfs([])
print(result)
print(len(result))

A = ['A','B','C','D']

def createPowerSet(A):
    result = []
    n = len(A)
    
    def combinations(combination, j, depth):
        if len(combination) == depth:
            if combination not in result:
                result.append(combination)
        else:
            for i in range(j,n):
                combinations(combination+[A[i]], i+1, depth)
    
    for startidx in range(n):
        for d in range(n+1): 
            combinations([], startidx, d)     
    
    return result


print(createPowerSet(A))



def restoreIPAddresses(s):
    res = []
    n = len(str)

    def dfs(combination, j, dots):
        #if number of dots == 3 append into res
        if  dots == 3:
            for c in combination.split("."):
                if int(c) > 255:
                    return
            res.append(combination)
        else:
            for i in range(j,n):

                dfs(combination+[])




    dfs("",0,0)



