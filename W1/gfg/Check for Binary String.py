# Given a non-empty sequence of characters s, return true if sequence is Binary, else return false.

# Examples:

# Input: s = "101"
# Output: true
# Explanation: Since string contains only '0' and '1', output is true.
# Input: s = "75"
# Output: false
# Explanation: Since string contains digits other than '0' and '1', output is false.

# Return true if s is binary, else false
class Solution:
    def isBinary(self, s):
        for ch in s:
            if ch != '0' and ch != '1':
                return False
        return True      
            
x=Solution()
print(x.isBinary('101'))

class Solution:
    def binary(self, s):
        return set(s).issubset({'0', '1'})
    
x=Solution()
print(x.binary('101'))