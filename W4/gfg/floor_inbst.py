# You are given a BST(Binary Search Tree) with n number of nodes and value x. 
# your task is to find the greatest value node of the BST which is smaller than or equal to x.
# Note: when x is smaller than the smallest node of BST then returns -1.

# Examples:

# Input:
# n = 7               2
#                      \
#                       81
#                     /     \
#                  42       87
#                    \       \
#                     66      90
#                    /
#                  45
# x = 87
# Output: 87
# Explanation: 87 is present in tree so floor will be 87.

class Node:
    def __init__(self,data):
        self.data = data 
        self.left = None 
        self.right = None 

class Solution:
    def floor(self,root,x):
        ans = -1
        curr = root 
        while curr is not None:
            if curr.data == x:
                return x.data
            elif curr.data > x:
                curr = curr.left 
            else:
                ans = True 
                curr = curr.right
        return ans
            
