# Given the root of a binary tree, your task is to find the maximum depth of the tree.

# Note: The maximum depth or height of the tree is the number of edges in the tree from the root to the deepest node.

# Examples:

# Input: root = [12, 8, 18, 5, 11]

# Output: 2
# Explanation: One of the longest path from the root(node 12) goes through node 8 to node 5, which has 2 edges.


def height(self,root):
    if root is None:
        return -1
    left_h = self.height(root.left)
    right_h = self.height(root.right)
    return 1 + max(left_h,right_h)

# val = list(map(int,input("Enter values:").split()))
# height(val[0])