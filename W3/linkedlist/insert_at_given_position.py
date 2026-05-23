#inset the element at given position

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None


class Linked_list:
    def __init__(self):
        self.data = None
    
    def insert_at_given_position(self, head, pos, x):
        new_node = Node(x)
        
        if pos == 1:
            new_node.next = head
            return new_node
        
        temp = head
        count = 1
        
        while temp and count < pos -1:
            temp = temp.next
            count += 1
        
        if temp is not None:
            new_node.next = temp.next
            temp.next = new_node

        return head
    
    def printLinkedList(self,head):
        
        temp = head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")
        
        
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)     
x=Linked_list()
x.insert_at_given_position(head, 3, 25)
x.printLinkedList(head)