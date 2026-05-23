# Given a string s which may contain lowercase and uppercase characters. The task is to remove all duplicate characters from the string 
# and find the resultant string. The order of remaining characters in the output should be same as in the original string.

# Example 1:

# Input: s = "geEksforGEeks"
# Output: "geEksforG"
# Explanation: After removing duplicate characters such as E, e, k, s, we have string as "geEksforG".

class Solution:
    def removeDuplicates(self, s):
	    # code here
        unique=[]
        for i in s:
            if i not in unique:
                unique.append(i)
        return "".join(unique)
    
x=Solution()
print(x.removeDuplicates("geEksforGEeks"))
     
     