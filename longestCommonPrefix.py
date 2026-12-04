from itertools import zip_longest
from collections import defaultdict
from collections import Counter



def myfunc(n):
    return len(n)

strs = ["flower", "flow", "flight"]
# shortestlen = min(list(map(myfunc, strs)))
# print(shortestlen)
shortestlen = 1000
for i, v in enumerate(strs):
    if shortestlen > len(v):
        shortestlen = len(v)
        print(f"index {i}")


while True:
    prefix=strs[0][:shortestlen]
    print(f"testing {prefix}")
    if all(s.startswith(prefix) for s in strs):
        print(f"final {prefix}")
        break
    shortestlen -= 1

print(prefix)


strings = ['foo_a', 'foo_b','foo_c','fnordsadsad']
assert len(strings) > 1
threshold = len(strings)
prefix = []
prefixes = []
for chars in zip_longest(*strings, fillvalue=''):
    print(chars)



def longestWord(words):
    d = defaultdict(list)
    for word in words:
        d[len(word)].append(word)
    for i in sorted(d.keys(), reverse=True):
        temp = sorted(d[i])
        for word in temp:
            notfound = True
            j = 1
            while j < len(word):
                if word[0:j] not in words:
                    break
                j+=1
            if j == len(word):
                return word
            

print(longestWord(words = ["a", "banana", "app", "appl", "ap", "apply", "apple"]))

def findLongestWord(s, d):
    words = sorted(d)
    c2 = Counter(s)
    d = defaultdict(list)
    for word in words:
        d[len(word)].append(word)
    for i in sorted(d.keys(), reverse=True):
        for word in d[i]:
            c1 = Counter(word)
            found = True
            for letter,count in c1.items():
                if letter not in c2.keys() or c1[letter] > c2[letter]:
                    found = False
                    break
            if found:
                return word


def findLongestWord2( S, D):
    D.sort(key = lambda x: (-len(x), x))
    for word in D:
        i = 0
        for c in S:
            if i < len(word) and word[i] == c:
                i += 1
        if i == len(word):
            return word
    return ""

print(findLongestWord2( "abpcplea", ["ale","apple","monkey","plea"]))
print(findLongestWord2( "abpcplea", ["a","b","c"]))
print(findLongestWord2("aewfafwafjlwajflwajflwafj", ["apple","ewaf","awefawfwaf","awef","awefe","ewafeffewafewf"]))



