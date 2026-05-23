class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
    
class Doubly_Linked_list:
    def __init__(self):
        self.head = None
    
    def insert_at_end(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next
        
        temp.next = new_node
        new_node.prev = temp
        
    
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
            print(temp.data, end = "<->")
            temp = temp.next
        print("None")
        

val = list(map(int, input("Enter values: ").split()))
d1 = Doubly_Linked_list()
for i in val:
    d1.insert_at_end(i)

d1.print_list()
d1.delete_at_end()
d1.print_list()
        


            