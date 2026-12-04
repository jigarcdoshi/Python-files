from collections import deque

d = deque()
for i in range(10):
    d.append(i)

for j in range(len(d)):
    print(d[j])
    