
s = "()))()()()()("

incorrectIndex = []
openbrackets = []
closebrackets = []
for i,v in enumerate(s):
    if v == "(":
        openbrackets.append(i)
        incorrectIndex.append(i)
    if v == ")":
        if len(openbrackets) == 0: 
            incorrectIndex.append(i)
            closebrackets.append(i)
        else:
            openbrackets.pop()
            incorrectIndex.pop()
            

print(incorrectIndex)
print(openbrackets)
print(closebrackets)
