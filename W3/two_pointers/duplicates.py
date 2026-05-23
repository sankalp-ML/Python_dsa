#using two pointers

class Solution:
    def duplicate(self,arr):
        slow = 0
        for fast in range(len(arr)-1):
            if arr[fast] != arr[slow]:
                slow += 1
                arr[slow] = arr[fast]
        arr.pop(slow + 1)
        return arr

x=Solution()
arr=[1,2,3,3,4]
print(x.duplicate(arr))


        
        