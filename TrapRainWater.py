height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
maxleftwall = 0
leftwall = [0] * (len(height))
rightwall =[0] * (len(height))

j = len(height)-1
while j >= 0:
    rightwall[j-1] = max(height[j], rightwall[j])
    j = j-1

rightwall[len(height)-1] = 0
sum = 0

for i in range(1, len(height)):
    leftwall[i] = max(leftwall[i-1], height[i-1])
    capacity = min( rightwall[i], leftwall[i] ) - height[i] 
    if capacity > 0:
        sum = sum + capacity

# print(leftwall)
# print(height)
# print(rightwall)

print(sum) 
    