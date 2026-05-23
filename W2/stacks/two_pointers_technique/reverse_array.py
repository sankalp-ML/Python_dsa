# Reverse an array in place.

class Solution:
    def reversearray(self, arr):
        left = 0
        right = len(arr) - 1
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1
        return arr
            
x=Solution()
print(x.reversearray([4,3,2,1]))