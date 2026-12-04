s = ")()())"

maxlen = 0
stack = [-1]
for i,v in enumerate(s):
    if v == "(":
        stack.append(i)
    if v == ")":
        stack.pop()
        if len(stack): 
            maxlen = max(i-stack[len(stack)-1], maxlen)
        else:
            stack.append(i)

print(maxlen)

