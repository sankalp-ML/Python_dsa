# # Stack using deque
# # deque is optimized for both ends.

from collections import deque

class Stack:

    def __init__(self):
        self.st = deque()

    def push(self, x):
        self.st.append(x)
        return f'Pushed to Stack'

    def pop(self):
        if self.st:
            return f'Popped {self.st.pop()} from Stack'
        
    def top(self):
        if not self.st:
            return 'Stack is Empty\n'
        return self.st[-1]
    
    def size(self):
        return f'Size of Stack: {len(self.st)}'
    
    
    
    def switch(self, choice):

        operations = {
            1 : self.push,
            2 : self.pop,
            3 : self.top,
            4 : self.size
        }

        return operations.get(choice, None)
    
c = Stack()

while True:
    print('Stack Operations: \n1. Push\n2. Pop\n3. Top\n4. Size\n5. Exit\n')
    choice = int(input("Enter your Choice: "))

    operation = c.switch(choice)

    if choice == 5:
        print('Exiting...')
        break

    if not operation:
        print("Invalid Choice...")
        continue
    
    if choice == 1:
        val = int(input("Enter the element to push: "))
        operation(val)

    else:
        result = operation()
        if result is None:
            print('Stack is Empty')

        else:
            print(result)
            
            
            
            

from collections import deque
class Stack:
    def __init__(self):
        self.q = deque()
    
    def push(self, x):
        self.q.append(x)
        return f'{x} pushed to stack'
    
    def pop(self):
        if not self.q:
            print(f'Stack is empty')
        return f'Popped {self.q.pop()}'
    
    def top(self):
        if not self.q:
            print(f'Stack is empty')
        return f'The top of the stack is {self.q[-1]}'
    
    def size(self):
        return f'The size of the stack is {len(self.q)}'

s=Stack()

while True:
    print('1.Push')
    print('2.Pop')
    print('3.Top')
    print('4.Size')
    print('5.Exit')
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        x = int(input("Enter the element to push: "))
        print(s.push(x))
        
    elif choice == 2:
        print(s.pop())
    
    elif choice == 3:
        print(s.top())
    
    elif choice == 4:
        print(s.size())
        
    elif choice == 5:
        print("exiting...")
        break
    else:
        print("invalid choice")
        