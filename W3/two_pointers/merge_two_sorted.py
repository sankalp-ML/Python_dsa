class Solution:
    def merge_sorted(self,arr1, arr2):
        i, j = 0, 0
        res = []
        while i<len(arr1) and j < len(arr2):
            if arr1[i] < arr2[j]:
                res.append(arr1[i])
                i += 1
            else:
                res.append(arr2[j])
                j += 1
        
        res.extend(arr1[i:])
        res.extend(arr2[j:])
        
        return res

x=Solution()
arr1 = [1,2,3,4,5]
arr2 = [6,7,8,9]
print(x.merge_sorted(arr1,arr2))