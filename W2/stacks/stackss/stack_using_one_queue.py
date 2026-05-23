#stacks can br implemented using single queue
#the main logic is that in deque the element added at the rear but we should make it front
#we should do rotation


from collections import deque

class Solution:
    def __init__(self):
        self.q = deque()
        
    def push(self, x):
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())
        
    def pop(self):
        if self.q:
            self.q.popleft()
            
    def top(self):
        if not self.q:
            return -1
        return self.q[0]
    
    def size(self):
        return len(self.q)
    
#stacks using double ended queues
#queues usually follow first in first out order
#double ended queues aloows fast insertion and deletion at both the end


from collections import deque
class Stack:
    def __init__(self):
        self.st = deque()
    
    def push(self, x):
        self.st.append(x)
    
    def pop(self):
        if self.st:
            return self.st.pop()
    
    def top(self):
        if not self.st:
            return -1
        return self.st[-1]
    
    def size(self):
        return len(self.st)

x = Solution()
x.push(30)
x.push(20)
x.pop()
print(x.top())
print(x.size())