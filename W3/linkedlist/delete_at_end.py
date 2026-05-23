class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
    
class Linked_list:
    def __init__(self):
        self.head = None
        
    def insert_at_beginning(self,data):
        new_node = Node(data)
        
        if self.head is None:
            self.head = new_node
            return
        new_node.next = self.head
        self.head = new_node
    
    def delete_at_end(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = None
            return
        
        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next = None
        
    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end = "->")
            temp = temp.next
        print("None")


val=list(map(int, input("Enter values:").split()))
l1 = Linked_list()
for i in val:
    l1.insert_at_beginning(i)

l1.print_list()
l1.delete_at_end()
l1.delete_at_end()
l1.print_list()
    
        
        
         