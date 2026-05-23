class Node:
    def __init__(self,data):
        self.data = data
        self.left = None 
        self.right = None
        
def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.data,end = " ")
    inorder(root.right)

def preorder(root):
    if root is None:
        return
    print(root.data, end = " ")
    preorder(root.left)
    preorder(root.right)
    
def postorder(root):
    if root is None:
        return 
    postorder(root.left)
    postorder(root.right)
    print(root.data,end= " ")

root = Node('A')
root.left = Node('B')
root.right = Node('C')
root.left.left = Node('D')
root.left.right = Node('E')
root.right.left = Node('F')
root.right.right = Node('G')

print("Inorder: ")
inorder(root)

print("\nPostorder: ")
postorder(root)

print("\nPreorder: ")
preorder(root)