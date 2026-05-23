class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
    
class Linked_list:
    def __init__(self):
        self.head = None
    
    def insert_at_begining(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return 
        new_node.next = self.head
        self.head = new_node
        
    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end = "->")
            temp = temp.next
        print('None')


ll=Linked_list()
ll.insert_at_begining(20)
ll.insert_at_begining(10)
ll.print_list()