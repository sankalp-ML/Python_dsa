# Given head of a singly linked list. 
# The task is to find the length of the linked list, where length is defined as the number of nodes in the linked list.
# Input: head : 1->2->3->4->5

# Output: 5
# Explanation: Length of the linked list is 5, as there 
# are 5 nodes present in it.


# class LinkedList:
#     def __init__(self,data):
#         self.head=data
#         self.tail=None

class Solution:
    def getCount(self, head):
        # code here
        count = 0
        temp = head
        
        while temp:
            count += 1
            temp = temp.next
        return count
        
        
