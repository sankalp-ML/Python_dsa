# You are given a list that contains integers. You need to return the sum of the list.

# Examples:

# Input: arr = [54, 43, 2, 1, 5]
# Output: 105
# Explanation: Just sum it 54 + 43 + 2 + 1 + 5 = 105.


def listSum(arr):
    #code here
    sum=0
    for i in arr:
        sum += i
    return sum


arr=[12,34,52,44]
print(listSum(arr))