from collections import defaultdict
class TreeNode:
    def __init__(self):
        self.children = defaultdict(TreeNode)
        self.endhere = False

class Trie(object):
    
    def __init__(self):
        self.root = TreeNode()    

    def insert(self, word):
        l = len(word)
        current = self.root
        for i in range(l):
            if word[i] not in current.children:
                node = TreeNode()
                current.children[word[i]] = node
            current = current.children[word[i]]
        current.endhere = True
        return self.root

    def search(self, word):
        l = len(word)
        current = self.root
        for i in range(l):
            if word[i] not in current.children:
                return False
            current = current.children[word[i]]
        return current.endhere


    def startsWith(self, prefix):
        l = len(prefix)
        current = self.root
        for i in range(l):
            if prefix[i] not in current.children:
                return False
            current = current.children[prefix[i]]
        return True


obj = Trie()
root = obj.insert("apple")
print(root)
print(obj.search("apple"))
print(obj.search("app"))
print(obj.startsWith("app"))
root = obj.insert("app")
print(obj.search("app"))