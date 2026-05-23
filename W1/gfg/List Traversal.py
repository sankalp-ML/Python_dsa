# You are given a list that contains integers. 
# You need to print the elements of the list with a space between them.
# Note: Do not add a new line at the end.

# Input: arr[] = [54, 43, 2, 1, 5]
# Output: 54 43 2 1 5
# Explanation: Just traverse and print the numbers.

def listTraversal(arr):
    #code here
    for i in arr:
        print(i,end =' ')
    
        
        
# x=listTraversal([1,2,3,4,5,6])
# print(x)
x=list(map(int,input().split()))
print(listTraversal(x))