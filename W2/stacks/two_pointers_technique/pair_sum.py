# Given a sorted array, find if there exists a pair with sum = target.

class Solution:
    def pairsum(self, arr, target):
        left = 0
        right = len(arr) - 1
        
        while left < right:
            sule = arr[left] + arr[right]
            
            if sule == target:
                return True
            
            elif sule<target:
                left += 1
            
            else:
                right -= 1
        return False



x=Solution()
print(x.pairsum([2,4,4,7,9],13))