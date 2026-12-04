from collections import defaultdict
class File: 
    filename = ""
    def __init__(self, filename):
        self.filename = filename
        pass 

class DirectoryNode: 
    def __init__(self, name):
        self.name = name
        self.listOFFiles  = []
        self.subdirectory = defaultdict(DirectoryNode)

    def add(self, filename):
        self.listOFFiles.append(filename)

    def getallFiles(self):
        return self.listOFFiles

    def remove(self, filename): 
        self.listOFFiles.remove(filename)

    def getname(self):
        return self.name 

class Trie(object): 
    def __init__(self):
        self.root = DirectoryNode("root")
        
    def getroot(self):
        return self.root
    
    def traverseToDirectory(self, directoryPath:str) -> DirectoryNode:
        path = list(directoryPath.split("/")) 
        print(path)
        curr = self.root 
        for dir in path: 
            if dir in curr.subdirectory:
                curr = curr.subdirectory[dir]
        return curr

    


directoryStructure = Trie()
root = directoryStructure.getroot()


file1 = File("file1")
file2 = File("file2")
directory1 = DirectoryNode("dir1")
directory1.add(file1)
directory1.add(file2)

subDir1 = DirectoryNode("subdir1")
file3 = File("file3")
subDir1.add(file3)

directory1.subdirectory[subDir1.getname()] = subDir1

directory2 = DirectoryNode("dir2")
directory2.add(file1)
directory2.add(file2)

root.subdirectory[directory1.getname()] = directory1
root.subdirectory[directory2.getname()] = directory2
print(root)

directory = directoryStructure.traverseToDirectory("dir1/subdir1")
files = directory.getallFiles()
for file in files: 
    print(file.filename)



word  = "catsdogs"
word_dict = ["cats", "dogy"]


def word_break(word, word_dict):
    res = []
    def helper( currword, word_dict, currPath, memo): 
        if len(currword) == 0:
            res.append(currPath)
            print(currPath) 
            return True
        if currword in memo:
            print(currword)
            return False
        for i in range(len(currword)+1):
            left = currword[:i]
            right = currword[i:]
            if left in word_dict and helper(right, word_dict, currPath+[left], memo):
                return True
        memo[currword] = False
        return False

    helper( word, word_dict, [], {})
    print(res)

word_break(word, word_dict)