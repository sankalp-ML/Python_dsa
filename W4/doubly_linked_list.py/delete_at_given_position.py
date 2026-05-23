#using two pointer logic 
#head and tail

class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class Doubly_linked_list:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def insert_at_begining(self,data):
        new_node = Node(data)
        
        if self.head is None:
            self.head = None
            self.tail = None
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node
    
    def delete_at_given_position(self, pos):
        if self.head is None:
            print("List is empty")
            return

    
        if pos == 1:
        
            if self.head == self.tail:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next
                self.head.prev = None
            return

        temp = self.head
        count = 1

        while temp and count < pos:
            temp = temp.next
            count += 1

        if temp is None:
            print("Position out of range")
            return

    
        if temp == self.tail:
            self.tail = self.tail.prev
            self.tail.next = None
            return

    
        temp.prev.next = temp.next
        temp.next.prev = temp.prev