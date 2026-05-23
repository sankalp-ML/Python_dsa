# You are given three inputs a, b, c. You need to create a list and append a, b, c to the list and then return that list.

# Examples:

# Input: a = 1, b = 2, c = 3
# Output: 1 2 3
# Explanation: Just create a list and append 1 2 3 to it. Then return [1,2,3] list.

def appendToList(a,b,c):
    #code here
    m=[]
    # m.append(a)
    # m.append(b)
    # m.append(c)
    # return m
    m.extend([a,b,c])
    return m

print(appendToList(1,2,3))