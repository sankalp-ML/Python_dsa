class Solution:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None

class Dobly_linked_list:
    def __init__(self):
        self.head = None
    
    def delete_at_begining(self):
        if self.head is None:
            return
        
        self.head = self.head.next
        
        if self.head:
            self.head.prev = None
            

