class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class Doubly_linked_list:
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
    
    def inert_at_given_position(self,data,pos):
        new_node = Node(data)
        
        if pos == 1:
            if self.head:
                self.head.prev = new_node
                new_node.next = self.head
            self.head = new_node
            return
        
        temp = self.head
        count = 1
        while temp and count < pos:
            temp = temp.next
            count += 1
        
        if temp is None:
            self.insert_at_end(data)
            return
        prev_node = temp.prev
        prev_node.next = new_node
        new_node.prev = prev_node
        new_node.next = temp
        temp.prev = new_node
    def print_list(self):
        temp = self.head 
        while temp:
            print(temp.data, end = "<->")
            temp = temp.next
        print("None")
        

# val = list(map(int,input("Enter values: ").split()))
d1 = Doubly_linked_list()
# for i in val:
#     d1.insert_at_end(i)

# d1.print_list()
d1.inert_at_given_position(23, 2)
d1.print_list()