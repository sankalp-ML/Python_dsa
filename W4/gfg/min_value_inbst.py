# Given the root of a Binary Search Tree. Your task is to find the minimum element in this given BST.

# Examples

# Input: root = [5, 4, 6, 3, N, N, 7, 1]
# ex-1
# Output: 1
# Explanation: The minimum element in the given BST is 1.


class Solution:
    def minValue(self,root):
        if root is None:
            return None
        curr = root
        while curr.left:
            curr = curr.left
        return curr.data