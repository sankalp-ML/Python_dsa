# What is a Linked List?
    # A Linked List is a linear data structure where elements are stored in nodes, and each node contains:
    # data
    # next (pointer to next node)

# Unlike arrays:
# ❌ Not stored in contiguous memory
# ✅ Dynamic size
# ✅ Efficient insertions/deletions

# Structure of Linked List
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None

# And Linked List class:
# class LinkedList:
#     def __init__(self):
#         self.head = None -->


# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None



# Insert a new node at the end of a singly linked list.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
class Linked_List:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def print_list(self):
        temp = self.head

        while temp:
            print(temp.data, end = "-->")
            temp = temp.next
        print('None')
    
ll = Linked_List()
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.print_list()
