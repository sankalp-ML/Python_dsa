#implement binary search 
# if multiple occurences are there  return smallest index


class Solution():
    def binary_search1(self,arr,x):
        
        # Check if array is sorted
        for i in range(len(arr)-1):
            if arr[i] > arr[i+1]:
                break
        arr.sort()
            
        low = 0
        high = len(arr) - 1
        ans = -1
        
        # implement Binary search
        while low <= high:
            mid = (low + high) // 2
            
            if arr[mid] == x:
                ans = mid
                high = mid -1
                
            elif x > arr[mid]:
                low = mid + 1
                
            else:
                high = mid - 1
                
        return ans

x=Solution()
print(x.binary_search1([2,4,4,5],4))
                