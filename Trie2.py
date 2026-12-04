from collections import defaultdict
class Node(object):
    def __init__(self):
        self.children = defaultdict(Node)
        self.children['.'] = 1
        self.endHere = False
    
class TrieNode(object):
    def __init__(self):
        self.root = Node()

    def addWord(self, word):
        curr = self.root
        for l in word:
            if l not in curr.children:
                curr.children[l] = Node()
            curr = curr.children[l]
        curr.endHere = True

    def searchWord(self, word):
        
        def dfs(word, j, curr):
            for l in word:
                if l != '.':
                    if l not in curr.children:
                        return False
                    curr = curr.children[l]
                if l == '.':
                    found = False
                    for i in curr.children:
                        if i != '.':
                            found = found | dfs(word[j+1:], j+1, curr.children[i])
                    if not found:
                        return False
                    else:
                        return True
            return curr.endHere
        return dfs(word, 0, self.root)


obj = TrieNode()
obj.addWord("bad")
obj.addWord("dad")
obj.addWord("mad")
print(obj.searchWord("bad"))
print(obj.searchWord(".ad"))
print(obj.searchWord("d.."))
print(obj.searchWord("dad"))

print(obj)

