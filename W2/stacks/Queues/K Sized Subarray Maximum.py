# Given an array arr[] of positive integers and an integer k. You have to find the maximum value for each contiguous subarray of size k.
# Return an array of maximum values corresponding to each contiguous subarray.

# Examples:

# Input: arr[] = [1, 2, 3, 1, 4, 5, 2, 3, 6], k = 3
# Output: [3, 3, 4, 5, 5, 5, 6]
# Explanation: 
# 1st contiguous subarray [1, 2, 3], max = 3
# 2nd contiguous subarray [2, 3, 1], max = 3
# 3rd contiguous subarray [3, 1, 4], max = 4
# 4th contiguous subarray [1, 4, 5], max = 5
# 5th contiguous subarray [4, 5, 2], max = 5
# 6th contiguous subarray [5, 2, 3], max = 5
# 7th contiguous subarray [2, 3, 6], max = 6
# Input: arr[] = [5, 1, 3, 4, 2], k = 1
# Output: [5, 1, 3, 4, 2]
# Explanation: When k = 1, each element in the array is its own subarray, so the output is simply the same array


class Solution:
    def maxOfSubarrays(self, arr, k):
        # code here
        sub=[]
        res = []
        window = arr[:k]
        res.append(max(window))
        # print(window)
        for i in range(k, len(arr)):
            window = window[1:] + [arr[i]]
            # print(window)
            res.append(max(window))
        return res
            

x=Solution()
arr = [5, 1, 3, 4, 2]
print(x.maxOfSubarrays(arr,1))


#optimal solution with reduced time complexity
from collections import deque
class Solution:
    def maxOfSubarrays(self, arr, k):
        dq = deque()
        res = []
        for i in range(len(arr)):
            if dq and dq[0] == i-k:
                dq.popleft()
            while dq and arr[dq[-1]] < arr[i]:
                dq.pop()
            dq.append(i)
            
            if i>= k-1:
                res.append(arr[dq[0]])
        return res


x=Solution()
arr = [5, 1, 3, 4, 2]
print(x.maxOfSubarrays(arr,1))



#simplegfg solution
def maxOfSubarrays(arr, k):
    n = len(arr)

    # to store the results
    res = []
  
    for i in range(0, n - k + 1):
      
        # Find maximum of subarray beginning
        # with arr[i]
        max = arr[i]
        for j in range(1, k):
            if arr[i + j] > max:
                max = arr[i + j]
        res.append(max)
  
    return res


x=Solution()
arr = [5, 1, 3, 4, 2]
print(x.maxOfSubarrays(arr,3))