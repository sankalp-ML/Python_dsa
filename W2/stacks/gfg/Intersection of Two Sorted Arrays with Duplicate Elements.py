# Given two sorted arrays a[] and b[], where each array may contain duplicate elements , 
# the task is to return the elements in the intersection of the two arrays in sorted order.

# Intersection of two arrays can be defined as the set containing distinct common elements that are present in both of the arrays.
# Examples:

# Input: a[] = [1, 2, 3, 4, 5], b[] = [1, 2, 3, 6, 7]
# Output: 1 2 3
# Explanation: Distinct elements in both the arrays are: 1 2 3.
# Input: a[] = [2, 2, 3, 4, 5], b[] = [1, 1, 2, 3, 4]
# Output: 2 3 4
# Explanation: Distinct elements in both the arrays are: 2 3 4.
# Input: a[] = [1, 1, 1, 1, 1], b[] = [2, 2, 2, 2, 2]
# Output: []
# Explanation: No common elements.

#User function Template for python3
class Solution:
    def intersection(self, a, b):
        s = set(a)
        res = set()

        for x in b:
            if x in s:
                res.add(x)

        return sorted(res)

        
x=Solution()
print(x.intersection([2, 2, 3, 4, 5], [1, 1, 2, 3, 4]))