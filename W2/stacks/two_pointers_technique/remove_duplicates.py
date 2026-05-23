# remove duplicates in place in a sorted array

class Solution:
    def dupli(self, arr):
        if not arr:
            return 0
        slow = 0
        for fast in range(1,len(arr)):
            if arr[fast] != arr[slow]:
                slow += 1
                arr[slow] = arr[fast]
        return slow + 1


x=Solution()
print(x.dupli([1,2,3,4,5,5]))