# Given an array arr[] of integers and another integer target. Determine if there exist two distinct indices such that the sum of their elements is equal to the target.

# Examples:

# Input: arr[] = [0, -1, 2, -3, 1], target = -2
# Output: true
# Explanation: arr[3] + arr[4] = -3 + 1 = -2
# Input: arr[] = [1, -2, 1, 0, 5], target = 0
# Output: false
# Explanation: None of the pair makes a sum of 0
# Input: arr[] = [11], target = 11
# Output: false
# Explanation: No pair is possible as only one element is present in arr[]


# class Solution:
#     def twoSum(self, arr, target):
#         left = 0
#         right = len(arr) - 1
#         for i in range(len(arr)):
#             if arr[left] + arr[right] == target:
#                 return True
#             left  += 1
#             right -= 1
#         return False
    
# x=Solution()
# print(x.twoSum([0, -1, 2, -3, 1], -2))


# #not true for all
# class Solution:
#     def twoSum(self, arr, target):
#         for i in range(len(arr)-1):
#             if arr[i] + arr[i+1] == target:
#                 return True
#         return False            


# x=Solution()
# print(x.twoSum([1, -2, 1, 0, 5], 0))



class Solution:
    def twoSum(self, arr, target):
        arr.sort()
        left = 0
        right = len(arr) - 1
        while left < right:
            sumi = arr[left] + arr[right]
        
            if sumi == target:
                return True
            elif sumi<target:
                left += 1
            else:
                right -= 1
        return False
        
    
x=Solution()
print(x.twoSum([1, -2, 1, 0, 5], 0))
        