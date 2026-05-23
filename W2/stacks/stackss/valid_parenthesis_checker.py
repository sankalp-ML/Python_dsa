# “We use a stack to push opening brackets and pop them when matching closing brackets appear; 
# if any mismatch occurs or the stack isn’t empty at the end, the parentheses are invalid.”

def isValid(s):
    stack = []

    for ch in s:

        # if opening bracket → push
        if ch == '(' or ch == '{' or ch == '[':
            stack.append(ch)

        # if closing bracket ')'
        elif ch == ')':
            if not stack or stack[-1] != '(':
                return False
            stack.pop()

        # if closing bracket '}'
        elif ch == '}':
            if not stack or stack[-1] != '{':
                return False
            stack.pop()

        # if closing bracket ']'
        elif ch == ']':
            if not stack or stack[-1] != '[':
                return False
            stack.pop()

    # if stack empty → valid
    return len(stack) == 0


print(isValid('{[(]}'))

            


#or

class Solution:
    def isValid(self, s):
        st =[]
        op = {')':'(', ']':'[', '}':'{'}
        for ch in s:
            if ch  in op.values:
                st.append(ch)
            elif ch  in op:
                if not st or st.pop() != op[ch]:
                    return False
            
        return not st 
    
print(isValid('{[(]}'))