# Given the root of a Binary Search Tree. Your task is to find the minimum element in this given BST.

# Examples

# Input: root = [5, 4, 6, 3, N, N, 7, 1]
# ex-1
# Output: 1
# Explanation: The minimum element in the given BST is 1.




class Node:
    def __init__(self,data):
        self.data = data
        self.left = None 
        self.right = None 

class Solution:
    def minValue(self,root):
        if root is None:
            return
        curr = root
        while curr.left:
            curr = curr.left
        return curr.data 
    

root = Node(5)
root.left = Node(10)
root.right = Node(15)
root.left.left = Node(12)
root.left.right = Node(18)

x = Solution()
print(x.minValue(root))