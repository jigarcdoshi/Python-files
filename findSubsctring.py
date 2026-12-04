import collections
class Solution(object):
    def findSubstring(self, s, words):
        output = [] #initialize output 
        wordDict = collections.Counter(words)
        # corner cases
        if not len(words) or not len(s):
            return output
        # print(len(s))
        l, n, w = len(s), len(words), len(words[0])
        if l < n*w:
            return output
        
        d = {} #create a map of words
        for word in words:
            if word in d:
                d[word]['count'] += 1
            else:
                d[word] = {"visited" : 0, "count" : 1}

        # print(d)

        for i in range(0,l-w):
            indexes=[k*len(j) + i for k,j in enumerate(words)]
            # print(f"checking indexes {indexes}")
            for word in d:
                d[word]['visited'] = 0
            
            for ii in indexes:
                word = s[ii:ii+w]
                if word in d and d[word]['visited'] < d[word]['count']:
                    d[word]['visited'] +=1
            checks = [d[word]['visited'] == d[word]['count'] for word in d] 
            if all(checks):
                output.append(i)
                i=i+n*w
            i=i+1
        return output    
                    







sol = Solution()
# # print(sol.findSubstring("wordgoodgoodgoodbestword", ["word","good","best","word"]))
print(sol.findSubstring("barfoothefoobarman", ["foo","bar"]))