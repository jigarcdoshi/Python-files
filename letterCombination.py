digits = "234"
result = []
if not digits:
    print(result)

numtoletter = { "1": [],
                "2": ["a","b","c"],
                "3": ["d","e","f"],
                "4": ["g","h","i"],
                "5": ["j","k","l"],
                "6": ["m","n","o"],
                "7": ["p","q","r","s"],
                "8": ["t","u","v"],
                "9": ["w","x","y","z"] 
              }
ans = ['']
for d in digits:
    new_ans = [i+j for i in ans for j in numtoletter[d] ]
    ans = new_ans
print(ans)


ans = ['']


for d in digits:
    new_ans = []
    for j in numtoletter[d]:
        for i in ans:
            new_ans.append(i+j)
    ans = new_ans
print(ans)

        




    
        



