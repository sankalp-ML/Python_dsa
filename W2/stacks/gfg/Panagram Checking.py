# Given a string s, check if it is a "Panagram" or not. Return true if the string is a Panagram, else return false.
# A "Panagram" is a sentence containing every letter in the English Alphabet either in lowercase or Uppercase.

# Examples:

# Input: s = "Bawds jog, flick quartz, vex nymph"
# Output: true
# Explanation: In the given string, there are all the letters of the English alphabet. Hence, the output is true.
# Input: s = "sdfs"
# Output: false
# Explanation: In the given string, there aren't all the letters present in the English alphabet. Hence, the output is false.

class Solution:
    def checkPangram(self,s):
        #code here
        letters = set()
        for ch in s.lower():
            if 'a' <= ch <= 'z':
                letters.add(ch)
        return len(letters) == 26
    
x = Solution()
print(x.checkPangram("Bawds jog, flick quartz, vex nymph"))