class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Linked_list:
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
        
    def delete_at_position(self,pos):
        if self.head is None:
            return
        if pos == 1:
            self.head = self.head.next
            return
        temp = self.head
        for i in range(pos - 2):
            if temp.next is None:
                return
            temp = temp.next
            
        if temp.next:
            temp.next = temp.next.next
        
    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end = "->")
            temp = temp.next
        print("None")
    
val = list(map(int,input("enter values: ").split()))
l1 = Linked_list()
for i in val:
    l1.insert_at_end(i)
l1.print_list()
l1.delete_at_position(2) 
l1.print_list()           
            
        
        