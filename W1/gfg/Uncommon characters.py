# # You are given two strings s1 and s2. Your task is to identify the characters that appear in either string 
# # but not in both (i.e., characters that are unique to one of the strings). Return the result as a sorted string.

# Examples:

# Input: s1 = "geeksforgeeks", s2 = "geeksquiz"
# Output: "fioqruz"
# Explanation: The characters 'f', 'i', 'o', 'q', 'r', 'u', and 'z' are present in either s1 or s2, but not in both.

class Solution:
    # Function to find uncommon characters between two strings.
    def uncommonChars(self, s1, s2):
        #code here
        res=''
        for ch in s1:
            if ch not in s2:
                res += ch
        for ch in s2:
            if ch not in s1:
                res += ch
                
        res = set(list(res))
        new_res=''
        for i in res:
            new_res += i
        return ''.join(sorted(new_res))
                