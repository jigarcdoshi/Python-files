
height = [1,8,6,2,5,4,8,3,7]
currmax = 0
for i in range(0,len(height)):
    for j in range(i,len(height)):
        minheight = min(height[i], height[j])
        currmax = max(currmax, minheight*(j-i))

print(f"{currmax}")


i = 0
j = len(height)-1
currmax1 = 0
while i < j:    
    if height[i]  < height[j]:
        currmax1 = max(currmax1, height[i]*(j-i))
        i = i+1
    else:
        currmax1 = max(currmax1, height[j]*(j-i))
        j = j-1


print(f"{currmax1}")


        
    