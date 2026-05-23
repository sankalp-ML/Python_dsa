# Given an array arr[] of positive integers. Find the number of pairs of integers whose absolute difference equals to a given number k.
# Note: (a, b) and (b, a) are considered the same. Also, the same numbers at different indices are considered different.

# The answer is guaranteed to fit in a 32-bit integer.

# Examples:

# Input: arr[] = [1, 4, 1, 4, 5], k = 3
# Output: 4
# Explanation: There are 4 pairs with absolute difference 3, the pairs are {1, 4}, {1, 4}, {4, 1} and {1, 4}.

#User function Template for python3



class Solution:
    def countPairs(self, arr, k):
        freq = {}
        count = 0

        for num in arr:
            if num - k in freq:
                count += freq[num - k]
            if num + k in freq:
                count += freq[num + k]

            freq[num] = freq.get(num, 0) + 1

        return count



x= Solution()
print(x.countPairs( [1, 4, 1, 4, 5], 3))


