#remove occurences of all the values
#using two pointers

class Solution:
    def occurence(self,arr,val):
        slow = 0
        for fast in range (len(arr)):
            if arr[fast] != val:
                arr[slow] = arr[fast]
                slow += 1
        return slow
    
    
    
x=Solution()
arr = [3,2,2,3]
print(x.occurence(arr,3))
# print(arr[:k])