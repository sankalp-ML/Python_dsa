# You are given a list that contains integers. You need to return the length of the list.

# Examples:

# Input: arr = [54, 43, 2, 1, 5]
# Output: 5
# Explanation: The list contains 5 elements so its length is 5.


def listLength(arr):
    #code here
    length=0
    for i in arr:
        length +=  1
    return length


arr=[1,2,3,4,5,6]
print(listLength(arr))
        
    
