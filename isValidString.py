class Solution(object):
    def isValid(self, S):
        """
        :type S: str
        :rtype: bool
        """
        #in one pass of a string 
        #if there is letter b immiedietly following letter a 
        # then it has to be followed by c
        tempS = S 
        while len(tempS):
            newTempS = ""
            counta = countb = countc = 0
            if len(tempS) == 3 and tempS[0] + tempS[1] + tempS[2] == "abc":
                return True
            atleastOnce = False
            i=0
            n=len(tempS)
            while i < len(tempS):
                if n-i > 3 and tempS[i] + tempS[i+1] + tempS[i+2] == "abc":
                    atleastOnce = True
                    i=i+3
                    continue
                if tempS[i] == "a":
                    counta = counta+1
                    newTempS = newTempS + "a"
                if tempS[i] == "b":
                    countb += 1
                    if countb > counta:
                        return False
                    else:
                        newTempS = newTempS + "b"
                if tempS[i] == "c":
                    countc += 1
                    if countc > counta or countc > countb:
                        return False
                    else:
                        newTempS = newTempS + "c"
                i+=1

            if not atleastOnce:
                return False
            else:
                tempS = newTempS
                


sol = Solution()
print(sol.isValid("ababcc"))