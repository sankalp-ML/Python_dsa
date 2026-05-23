# Given two arrays arr1[] and arr2[], the task is to find the minimum number of elements to remove from each array such that no common elements exist between the two arrays.

# Examples:

# Input: arr1[] = [2, 3, 4, 5, 8], arr2[] = [1, 2, 3, 4]
# Output: 3
# Explanation: To remove all common elements, we need to delete 2, 3, and 4 from either array.
# Input: arr1[] = [1, 2, 3, 4], arr2[] = [5, 6, 7]
# Output: 0
# Explanation: There are no common elements between the arrays.





#notoptimal
class Solution:
    def minRemove(self, arr1, arr2):
        # code here.
        a1 = set(arr1)
        res = set()
        count = 0
        for val in arr2:
            if val in a1:
                res.add(val)
                count += 1
        return count


x= Solution()
print(x.minRemove([1, 2, 3, 4], [5, 6, 7]))
                
#optimalSolution


class Solution:
    def minRemove(self, arr1, arr2):
        freq1 = {}
        freq2 = {}

        for x in arr1:
            freq1[x] = freq1.get(x, 0) + 1

        for x in arr2:
            freq2[x] = freq2.get(x, 0) + 1

        removals = 0
        for x in freq1:
            if x in freq2:
                removals += min(freq1[x], freq2[x])

        return removals
