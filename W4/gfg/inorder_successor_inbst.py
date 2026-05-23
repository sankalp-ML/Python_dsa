# Given a BST, and a reference to a Node k in the BST. Find the Inorder Successor of the given node in the BST. 
# If there is no successor, return -1. 

# Examples :

# Input: root = [2, 1, 3], k = 2
#       2
#     /   \
#    1     3
# Output: 3 
# Explanation: Inorder traversal : 1 2 3 Hence, inorder successor of 2 is 3.
# Input: root = [20, 8, 22, 4, 12, N, N, N, N, 10, 14], k = 8
#              20
#             /   \
#            8     22
#           / \
#          4   12
#             /  \
#            10   14
# Output: 10
# Explanation: Inorder traversal: 4 8 10 12 14 20 22. Hence, successor of 8 is 10.

class Node:
    def __init__(self,data):
        self.data = data 
        self.left = None 
        self.right = None 
    
class Solution:
    def inorder_successor(self,root, x):
        successor = None 
        curr = root 
        while curr:
            if x.data < curr.data:
                successor = curr 
                curr = curr.left 
            else:
                curr = curr.right
        return successor.data  if successor else -1


