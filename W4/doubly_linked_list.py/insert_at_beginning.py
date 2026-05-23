class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class Doubly_linked_list:
    def __init__(self):
        self.head = None
    
        
    def insert_at_beginning(self, data):
        new_node = Node(data)
        
        if self.head is None:
            self.head = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node
    
    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data,end=' <-> ')
            temp = temp.next
        print("None")


val = list(map(int,input("enter values: ").split()))
d1 = Doubly_linked_list()
for i in val:
    d1.insert_at_beginning(i)

d1.print_list()
            