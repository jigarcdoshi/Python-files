def twoSum(nums,target,ans, minpoint):
    d = {}
    diff = 10000
    for i,v in enumerate(nums):
        if target-v in d:
            ans[diff] = [v,target-v,-target]
            break
        if v+(target-v)+target < diff:
            diff = (v+(target-v)+target) - minpoint
            ans[diff] = [v,target-v,-target]
        d[v] = i
    return ans

nums = [12,5,-12,4,-11,11,2,7,2,-5,-14,-3,-3,3,2,-10,9,-15,2,14,-3,-15,-3,-14,-1,-7,11,-4,-11,12,-15,-14,2,10,-2,-1,6,7,13,-15,-13,6,-10,-9,-14,7,-12,3,-1,5,2,11,6,14,12,-10,14,0,-7,11,-10,-7,4,-1,-12,-13,13,1,9,3,1,3,-5,6,9,-4,-2,5,14,12,-5,-6,1,8,-15,-10,5,-15,-2,5,3,3,13,-8,-13,8,-5,8,-6,11,-12,3,0,-2,-6,-14,2,0,6,1,-11,9,2,-3,-6,3,3,-15,-5,-14,5,13,-4,-4,-10,-10,11]
nums = [-1, 2, 1, -4]
minpoint = 1 
# result = []
# indexresult = []
# for i,n  in enumerate(nums):
#     for j,k in enumerate(nums):
#         if j==i:
#             continue
#         else:
#             for m, l in enumerate(nums):
#                 if m == i or m == j:
#                     continue
#                 elif n + k + l == 0:
#                     newarr = [n,k,l]
#                     if all(sorted(newarr) != sorted(arr) for arr in result):
#                         result.append(newarr)
# print(result)

nums.sort()
ans = {minpoint:[]}
for i,v in enumerate(nums):
    twoSum(nums[i+1:],-v,ans, minpoint)
print(ans[minpoint])



#                     if not len(indexresult):
#                         indexresult.append(sorted([i,j,m]))
#                         result.append([n,k,l])
#                     else:
#                         found = False
#                         for arr in result:
#                             if sorted(newarr) == sorted(arr):
#                                 found = True
#                                 break
#                         if not found:   
#                             indexresult.append([i,j,m])
#                             result.append([n,k,l])
# print(indexresult)


# arr = [[n,m,l] for i,n in enumerate(nums) for j,m in enumerate(nums) if i!=j for k, l in enumerate(nums) if k!=i or k!=j]
# print(arr)
# newset = set()
# for i,a in enumerate(arr):
#     if a[0]+a[1]+a[2] == 0:
#         newset.add(tuple(sorted(a)))
# print(newset)
# print([list(i) for i in newset])


