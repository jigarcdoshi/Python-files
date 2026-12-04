def isValidparenthese(s): 
   # given a string s check if all parenthese are correct
   openSet = set("(", "[", "{") 
   closeDict = {
      ")" : "(",
      "]" : "[",
      "}" : "{"
   }
   openStack = []
   
   for c in s:
      if c in openSet:
         openStack.append(c)
      elif c in closeDict: 
         if not len(openStack) or  openStack.pop() != closeDict[c]:
            return False
   
   return not openStack 



def removeInvalidParentheses(s): 
   result = []
   if not len(s): 
      return []
   maxLength = [0]
   substrings = set()
   def helper(i, stringSoFar, count, s):
      if count < 0: 
         return
      if(i == len(s)):
         if count == 0: 
            if len(stringSoFar) > maxLength[0]:
               maxLength[0] = len(stringSoFar)
               substrings.clear()
            if len(stringSoFar) == maxLength[0]:
               substrings.add(stringSoFar)
         return 

      if(s[i] != "(" and s[i]!= ")"):
         helper(i+1, stringSoFar+s[i], count, s)
         return
      if(s[i] == "("): 
         helper(i+1, stringSoFar+"(", count+1, s)
      elif (s[i] == ")"):
         helper(i+1, stringSoFar+")", count-1, s)
      helper(i+1, stringSoFar, count, s)
   helper(0, "", 0, s)
   result = list(substrings)
   return result  


s = "(()"
print(removeInvalidParentheses(s))


def palindromicSubStrings(s): 

   if len(s) == 0 or len(s) == 1: 
      return len(s)
   mid = len(s) //2 
   #  even length ab ba divide vy 2 4/2 ==> 2 so right will begin wwit 2 and left will end at 1 
   #  odd length abcba  divide by 2 5 //2 ==> 2 but irgt will beign from 3 and left will end at 1 
   
   left = s[:mid] 
   if len(s) % 2 == 0:  
      right = s[mid:]
   else: 
      right = s[mid+1:]

   if(left == left[::-1]): 
      leftSide = 1 + palindromicSubStrings(left) 
   if(right == right[::-1]):
      rightSide = 1+ palindromicSubStrings(right)

   if(len(s) % 2) == 0: 
      return leftSide + rightSide 
   else:
      return   


def pathSum

# def combination():



