# you are given the head of a singly linked list. You have to reverse the linked list and return the head of the reversed list.

# Examples:

# Input:1->2->3->4
      
# Output: 4 -> 3 -> 2 -> 1
# Explanation: After reversing the linkedList


class Node:
      def __init__(self,data):
          self.data = data
          self.next = None

class Linked_list:
    def __init__(self):
        self.head = None
    
    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        new_node.next = self.head
        self.head = new_node
    
    def reverse_ll(self):
        if self.head is None or self.head.next is None:
            return
        prev = None
        curr = self.head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = prev
    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data,end = "->")
            temp = temp.next
        print("None")
        
values = list(map(int, input("Enter values: ").split()))

l1 = Linked_list()

# insert so that order remains same
for val in reversed(values):
    l1.insert_at_beginning(val)

l1.print_list()

l1.reverse_ll()
l1.print_list()
