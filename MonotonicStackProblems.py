
# def nextGreater(A):
#     stack = []
#     left = [0]*len(A)

#     for i in range(len(A)-1, -1, -1):
#         while(stack and stack[-1]<A[i]):
#             stack.pop()
#         if not len(stack):
#             left[i] = -1
#         else:
#             left[i] = stack[-1]
#         stack.append(A[i])
#     return left
# print(nextGreater([1,3,4,2]))

def nextGreaterElement(nums):
    if not len(nums):
        return []

    stack = []
    result = [-1] * len(nums) 
    for i in range(len(nums)): 
        while (stack and nums[i] > nums[stack[-1]]):
            index = stack.pop()
            result[index] = nums[i]
        stack.append(i)

    return result

nums= [3, 2, 5]
print(nextGreaterElement(nums))

def nextSmallerElement(nums):
    result = [-1] * len(nums)
    stack = []

    for i in range(len(nums)):
        while (stack and nums[i] < nums[stack[-1]]):
            index = stack.pop()
            result[index] = nums[i]
        stack.append(i)

    return result 

nums= [3, 2, 5]
print(nextSmallerElement(nums))


def previousGreaterElement(nums): 
    result = [-1] * len(nums)
    stack = [] 

    for i in range(len(nums)-1 , -1 , -1): 
        while (stack and nums[i] > nums[stack[-1]]): 
            index = stack.pop()
            result[index] = nums[i]
        stack.append(i)

    return result

nums= [3, 2, 5]
print(previousGreaterElement(nums))
