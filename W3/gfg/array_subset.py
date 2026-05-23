# Given two arrays a[] and b[], your task is to determine whether b[] is a subset of a[].

# Examples:

# Input: a[] = [11, 7, 1, 13, 21, 3, 7, 3], b[] = [11, 3, 7, 1, 7]
# Output: true
# Explanation: b[] is a subset of a[]
# Input: a[] = [1, 2, 3, 4, 4, 5, 6], b[] = [1, 2, 4]
# Output: true
# Explanation: b[] is a subset of a[]
# Input: a[] = [10, 5, 2, 23, 19], b[] = [19, 5, 3]
# Output: false
# Explanation: b[] is not a subset of a[]


from collections import Counter

class Solution:
    def isSubset(self, a, b):
        freqA = Counter(a)

        for x in b:
            if freqA[x] == 0:
                return False
            freqA[x] -= 1

        return True


class solution:
    def subset(self, a, b):
        a1 = set(a)
        b1 = set(b)
        return b1.issubset(a1)
    
x= solution()
print(x.subset([11, 7, 1, 13, 21, 3, 7, 3], [11, 3, 7, 1, 7]))

