#stacks using double ended queues
#queues usually follow first in first out order
#double ended queues allows fast insertion and deletion at both the end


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

x = Stack()
x.push(30)
x.push(20)
x.pop()
print(x.top())
print(x.size())
