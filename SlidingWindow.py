def maxTurbulenceSize(A):
    n = len(A)
    if not n :
        return 0 
    if n == 1:
        return 1
    maxlen = 1
    l = 0
    r = 1

    def validFlow(right, left, prevdirrection):
        if right > left and prevdirrection == -1:
            return True
        elif right < left and prevdirrection == 1:
            return True
        else:
            return False
   
    def setInitialDirection(l,r):
        while r < n and A[r] == A[l]:
            r+=1 
            l+=1
        if A[l] < A[r]:
            return (1, r) 
        if A[l] > A[r]:
            return (-1,r)

    previousdirrection, previouselement = setInitialDirection(l,r)
    r = r+1
    while r < n:
        if validFlow(A[r], previouselement, previousdirrection):
            previouselement = A[r]
            maxlen = max(maxlen, r-l+1)
            previousdirrection = previousdirrection*-1 
        else:
            l = r
            r = l+1  
            previousdirrection, previouselement = setInitialDirection(l, r)
        r+=1

    return maxlen

# A  = [9,4,2,10,7,8,8,1,9]
# print(maxTurbulenceSize(A))      


def maxSatisfied(customers, grumpy, X):

    n = len(customers)
    l = 0 
    r = X
    cust = []
    for i, v in enumerate(customers):
        cust.append(v*grumpy[i])
    # print(sum(cust))
    maxloss = -1
    loss = sum(cust[l:r-1])
    l1, r1 = 0, 0
    while r <= n:
        loss += cust[r-1]
        if loss >= maxloss:
            l1,r1, = l, r
        maxloss = max(maxloss, loss)
        loss-=cust[l]
        l+=1 
        r+=1
    # print(l1,r1)

    profit = 0
    for i in range(l1,r1):
        grumpy[i]= 0
    for i, v in enumerate(customers):
        if not grumpy[i]:
            profit+=v
    return profit
    

maxSatisfied(customers = [1,0,1,2,1,1,7,5], grumpy = [0,1,0,1,0,1,0,1], X = 3)