# # Given the root of a Binary Search Tree and a node value key, find if the node with value key is present in the BST or not.

# Input: root = [6, 2, 8, N, N, 7, 9], key = 8
    
# Output: true
# Explanation: 8 is present in the BST as right child of root.

'''
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def search(self, root, key):
        # code here
        curr = root
        while curr:
            if key == curr.data:
                return True
            elif key< curr.data:
                curr = curr.left
            elif key > curr.data:
                curr = curr.right
        return False 
            