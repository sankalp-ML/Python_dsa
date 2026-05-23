#level order = Breadth first search(BFS)

from collections import deque
class Node:
    def __init__(self,data):
        self.data = data
        self.left = None 
        self.right = None 

def level_order(root):
    if root is None:
        return 
    
    q = deque()
    q.append(root)
    
    while q:
        node = q.popleft()
        print(node.data,end = " ")
        
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)

root = Node('A')
root.left = Node('B')
root.right = Node('C')
root.left.left = Node('D')
root.left.right = Node('E')
root.right.left = Node('F')
root.right.right = Node('G')

level_order(root)