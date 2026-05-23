# Given a 1-based indexed integer array arr[] that is sorted in non-decreasing order, 
# along with an integer target. find two elements in the array such that their sum is equal to target. 
# If such a pair exists, return the indices of the two elements in increasing order. If no such pair exists, return [-1, -1].

# Examples:

# Input: arr[] = [2, 7, 11, 15], target = 9
# Output: 1 2
# Explanation: Since the array is 1-indexed, arr[1] + arr[2] = 2 + 7 =  9

from typing import List

class Solution:
    def Two_sum(self, arr: List[int], target: int) -> List[int]:
        for i in range(len(arr)):
            for j in range(i+1, len(arr)):
                if arr[i] + arr[j] ==  target:
                    return [i+1, j+1]
        return[-1, -1]

x=Solution()
print(x.Two_sum([2,4,5,1,6],6))     


#or

class Solution:
    def twoSum(self, arr, target):
        #code here
        seen={}
        for i  in range(len(arr)):
            needed = target - arr[i]
            
            if needed in seen:
                return [seen[needed] + 1 , i + 1]
            
            seen[arr[i]] = i
            
        return[-1,-1]
    
x=Solution()
print(x.twoSum([2,11,7,11],9))  