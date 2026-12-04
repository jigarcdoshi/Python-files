class MagicDictionary(object):
    
    def __init__(self):
        """
        Initialize your data structure here.
        """
        self.rec = {}

    def buildDict(self, dict):
        """
        Build a dictionary through a list of words
        :type dict: List[str]
        :rtype: None
        """
        for word in dict:
            for i in range(len(word)):
                abbr = word[:i]+"*"+word[i+1:]
                if abbr in self.rec:
                    self.rec[abbr].append(word)
                else:
                    self.rec[abbr] = [word]
        

    def search(self, word):
        """
        Returns if there is any word in the trie that equals to the given word after modifying exactly one character
        :type word: str
        :rtype: bool
        """
        for i in range(len(word)):
            abbr = word[:i]+"*"+word[i+1:]
            if abbr in self.rec:
                if len(self.rec[abbr]) > 1 or self.rec[abbr][0] != word:
                    return True
        return False
        


# Your MagicDictionary object will be instantiated and called as such:
obj = MagicDictionary()
obj.buildDict(["hello", "leetcode"])
param_2 = obj.search("hello")
param_3 = obj.search("hhllo")