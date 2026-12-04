def reverseWords(s):
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] != " ":
            j+=1
        k = j
        j=j-1    
        while i < j:
            s[i], s[j] = s[j], s[i]
            i+=1
            j-=1
        i=k+1
    i=0
    j=len(s)-1
    while i < j:
        s[i], s[j] = s[j], s[i]
        i+=1
        j-=1

    print(s)


def reverseWords(s):
    res = []
    temp = []
    for i in reversed(s):
        if i == " ":
            if len(temp):
                while len(temp):
                    res.append(temp.pop())
                res.append(" ")
        else:
            temp.append(i)
    while len(temp):
        res.append(temp.pop())

    return res
        
print(reverseWords(["t","h","e"," ","s","k","y"," ","i","s"," ","b","l","u","e"]))



def reverseWords2(s):
    s = s.split(" ")
    temp = []
    for i in s:
        if i == " " or i == "":
            continue
        else:
            temp.append(i)
            
    return " ".join(temp[::-1])

# print(reverseWords("the sky is blue"))
print(reverseWords2("a good   example"))



def compareVersion(version1, version2):
    s1 = version1.split('.')
    s2 = version2.split('.')
    # print(s1)
    # print(s2)
    l = max(len(s1), len(s2))
    for i in range(l):
        if i > len(s1)-1 and i <= len(s2)-1:
            for j in range(i, len(s2)):
                if int(s2[j]) > 0:
                    return -1
            break
        if i > len(s2)-1 and i <= len(s1)-1:
            for j in range(i, len(s1)):
                if int(s1[j]) > 0:
                    return 1
            break
        if int(s1[i]) > int(s2[i]):
            return 1
        elif int(s1[i]) < int(s2[i]):
            return -1
        
    return 0
            


print(compareVersion("1.0", version2 = "1.0.0"))
print(compareVersion("1.01", version2 = "1.001"))

print(compareVersion("7.5.2.3", version2 = "7.5.3"))


