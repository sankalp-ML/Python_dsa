# You are given an array of strings arr[] that represents a valid arithmetic expression written in Reverse Polish Notation 
# (Postfix Notation). Your task is to evaluate the expression and return an integer representing its value.

# Note: A postfix expression is of the form operand1 operand2 operator (e.g., "a b +"). 
# And the division operation between two integers always computes the floor value, i.e floor(5 / 3) = 1 and floor(-5 / 3) = -2.
# It is guaranteed that the result of the expression and all intermediate calculations will fit in a 32-bit signed integer.



import math

class Solution:
    def evaluatePostfix(self, arr):
        stack = []

        for token in arr:

            
            if token.lstrip('-').isdigit():
                stack.append(int(token))

            else:
                
                if len(stack) < 2:
                    return "Invalid Postfix Expression"

                b = stack.pop()
                a = stack.pop()

                if token == '+':
                    stack.append(a + b)

                elif token == '-':
                    stack.append(a - b)

                elif token == '*':
                    stack.append(a * b)

                elif token == '/':
                    stack.append(math.floor(a / b))

                elif token == '^':
                    stack.append(a ** b)

                else:
                    return "Invalid Operator"

        # FINAL VALIDATION
        if len(stack) != 1:
            return "Invalid Postfix Expression"

        return stack[0]


# # DRIVER CODE
# x = Solution()

# arr = ['-4','0','-','0','*','8','8','4','-','+','^']
# print(x.evaluatePostfix(arr))


# x = Solution()
# print(x.evaluatePostfix(['-4','0','-','0','*','8','8','4','-','+','^']))

    
x = Solution()
# arr = ['-4' ,'0','-',  '0', '*', '8', '8', '4', '-', '+',' ^']
print(x.evaluatePostfix(['-4' ,'0','-',  '0', '*', '8', '8', '4', '-', '+','^']))