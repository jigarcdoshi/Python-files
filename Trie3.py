from collections import defaultdict
class Node(object):
    def __init__(self, end=False):
        self.children = defaultdict(Node)
        self.end = end

class Trie(object):
    def __init__(self):
        self.root = Node()
    
    def insert(self, word):
        curr = self.root
        for l in word:
            if l not in curr.children:
                curr.children[l] = Node()
            curr=curr.children[l]
        curr.end = True

    def search(self, word):
        curr = self.root
        for l in word:
            if l not in curr.children:
                return False
            else:
                curr=curr.children[l]
        return curr.end
    
    def startsWith(self, prefix):
        curr = self.root
        for l in prefix:
            if l not in curr.children:
                return False
            else:
                curr=curr.children[l]
        return True