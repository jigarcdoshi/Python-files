nums = [1, 0, -1, 0, -2, 2]
target = 0
n=len(nums)

a = sorted(nums)
ans = set()
for i in range(n-3):
    for j in range(i+1, n-2):
        rem = target -(a[i] + a[j])
        l, r = j+1, n-1
        while l < r:
            if a[l] + a[r] == rem:
                ans.add(tuple([a[i], a[j], a[l], a[r]]))
                l += 1
            elif a[l]+a[r] < rem:
                l += 1
            else: 
                r -= 1

print(sorted([list(i) for i in ans]))


# nums = [-493,-482,-482,-456,-427,-405,-392,-385,-351,-269,-259,-251,-235,-235,-202,-201,-194,-189,-187,-186,-180,-177,-175,-156,-150,-147,-140,-122,-112,-112,-105,-98,-49,-38,-35,-34,-18,20,52,53,57,76,124,126,128,132,142,147,157,180,207,227,274,296,311,334,336,337,339,349,354,363,372,378,383,413,431,471,474,481,492,0, 0, 0, 6189]
# target = 6189
# print(len(nums))

# arr = [[a,b,c,d] for i,a in enumerate(nums)\
#                  for j,b in enumerate(nums) if j!=i\
#                  for k,c in enumerate(nums) if k!=i and k!=j \
#                  for l,d in enumerate(nums) if l!=i and l!=j and l!=k]

# print(len(arr))

# newset = set()

# for i, v in enumerate(arr):
#     if v[0]+v[1]+v[2]+v[3] == target:
#         newset.add(tuple(sorted(v)))
# print(newset)
# print([list(i) for i in newset])