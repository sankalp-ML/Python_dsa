class Solution:
    
    def swap(self, arr, i, j):
        arr[i], arr[j] = arr[j], arr[i]
        
    def partition(self, arr, low, high):
        pivot = arr[high]
        i = low - 1
        
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                self.swap(arr, i, j)
                
        self.swap(arr, i + 1, high)
        return i + 1
    
    def quickSort(self, arr, low, high):
        if low < high:
            
            pi = self.partition(arr, low, high)
            
            self.quickSort(arr, low, pi - 1)
            self.quickSort(arr, pi + 1, high)
        return arr


x = Solution()
arr = [2, 23, 3, 1, 12]
print(x.quickSort(arr, 0, len(arr) - 1))
