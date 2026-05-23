# Given a sentence s, your task is to remove all spaces and convert it to Camel Case. In Camel Case, words are joined without spaces, 
# the first word keeps its original case, and each subsequent word starts with an uppercase letter.

# Note: It is guaranteed that the sample test cases don't contain leading spaces.

# Examples:

# Input: s = "i got intern at geeksforgeeks"
# Output: "iGotInternAtGeeksforgeeks"
# Explanation: All spaces are removed and each word starts with a capital letter, 
# except the first word which retains its original capitalization.
# Input: s = "here comes the garden"
# Output: "hereComesTheGarden"
# Explanation: Spaces are removed and each word after the first is capitalized.
# Input: s = "coding is fun"
# Output: "codingIsFun"
# Explanation: Spaces are removed, the first word retains its original case, and each subsequent word starts with a capital letter.



class Solution:
    def CovertToCamelCase(sel, s):
        words = s.split()
        return words[0].lower() + ''.join(word.capitalize() for word in words[1:])


x=Solution()
print(x.CovertToCamelCase("i got intern at geeksforgeeks"))


#gfg solution
class Solution:
    def convertToCamelCase(self, s):
        res = []
        capitlizeNext = False
        
        for i in range(len(s)):
            
            if s[i] == ' ':
                capitlizeNext = True
                
            elif capitlizeNext:
                res.append(s[i].upper())
                capitlizeNext = False
            
            else:
                res.append(s[i])
            
        return ''.join(res)


x=Solution()
print(x.convertToCamelCase("i got intern at geeksforgeeks"))          