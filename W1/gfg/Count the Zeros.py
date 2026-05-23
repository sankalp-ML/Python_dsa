# Given an array arr of only 0's and 1's. 
# The array is sorted in such a manner that all the 1's are placed first and then they are followed by all the 0's. 
# Find the count of all the 0's.

# Examples:

# Input: arr[] = [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0]
# Output: 3
# Explanation: There are 3 0's in the given array.


#User function Template for python3

class Solution:
    def countZeroes(self, arr):
        # code here
        count=0
        for i in arr:
            if i==0:
                count += 1
        return count




x=Solution()
print(x.countZeroes([1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0]))



class Solution:
    def countZeroes(self, arr):
        count=0
        for i in range(len(arr)):
            if arr[i]==0:
                count=len(arr)-i
                break
        return count      
                
x=Solution()
print(x.countZeroes([1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0]))