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
    
    def insert_at_end(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
    def insert_at_position(self, pos,x):
        new_node = Node(x)
        if pos == 1:
            new_node.next = self.head
            return new_node
        temp = self.head
        count = 1
        while temp and count < pos-1:
            temp = temp.next
            count += 1
        if temp is not None:
            new_node.next = temp.next
            temp.next = new_node
        return self.head 
    
    def delete_at_begining(self):
        if self.head is None:
            return
        self.head = self.head.next
        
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
        


ll = Linked_list()

while True:
    print("\n--- Linked List Menu ---")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Position")
    print("4. Delete at Beginning")
    print("5. Delete at End")
    print("6. Delete at Position")
    print("7. Display List")
    print("8. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        data = int(input("Enter value: "))
        ll.insert_at_beginning(data)
        print(f"Inserted {data} at beginning")
    
    elif choice == 2:
        data = int(input("Enter value: "))
        ll.insert_at_end(data)
        print(f"Inserted {data} at end")
    
    elif choice == 3:
        pos = int(input("Enter position: "))
        data = int(input("Enter value: "))
        ll.insert_at_position(pos, data)
        print(f"Inserted {data} at {pos}")
        
    
    elif choice == 4:
        ll.delete_at_begining()
        print("Deleted element at beginning")
    
    elif choice == 5:
        ll.delete_at_end()
        print("Deleted element at end")
    
    elif choice == 6:
        pos = int(input("Enter position: "))
        ll.delete_at_position(pos)
        print(f"Deleted element at {pos}")
    
    elif choice == 7:
        ll.print_list()
    
    elif choice == 8:
        print("Exiting program...")
        break
    
    else:
        print("Invalid choice!")
        
    