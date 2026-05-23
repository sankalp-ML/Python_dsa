#stacks : stack is a data structure taht uses LIFO (last in first out) order
#two core operations : push and pop




#stack using lists:
#append() -> push
#pop() -> pop
class Stack:
    def __init__(self):
        self.Stack = []
        
    def push(self, x):
        self.Stack.append(x)
        
    def pop(self):
        if not  self.Stack:
            return 
        return self.Stack.pop()
    
    def top(self):
        if not self.Stack:
            return -1
        return self.Stack[-1]
    
    def size(self):
        return len(self.Stack)
    
x = Stack()
x.push(30)
x.push(20)
x.pop()
print(x.top())
print(x.size())




