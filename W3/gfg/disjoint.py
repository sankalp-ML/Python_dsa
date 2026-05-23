# Check for Disjoint
# Difficulty: EasyAccuracy: 68.83%Submissions: 2K+Points: 2
# Given two arrays a[] and b[], check if they are disjoint, i.e., there is no element common between both the arrays. Return true if if they are disjoint, otherwise, false.

# Examples:

# Input: a[] = [2, 34, 11, 9, 3], b[] = [2, 1, 3, 5]
# Output: false
# Explanation: 3 is common in both the arrays.
# Input: a[] = [12, 34, 11, 9, 3], b[] = [7, 2, 1, 5]
# Output: true 
# Explanation: There is no common element in both the sets.
# Input: a[] = [1, 2, 3, 4], b[] = [4, 3, 2, 1]
# Output: false
# Explanation: All the elements are common in both the arrays.

#User function Template for python3
class Solution:
    # Function to check if two arrays are disjoint
    def areDisjoint(self, a, b):
        #code here
        for i in a:
            if i in b:
                return False
        return True
    
    
class solution:
    def disjoint(self, a, b):
        return set(a).isdisjoint(set(b))\
            
            
            
x= solution()
print(x.disjoint([2, 34, 11, 9, 3], [2, 1, 3, 5]))