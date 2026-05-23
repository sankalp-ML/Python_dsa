# Given an array arr[], the task is to find the maximum distance between two occurrences of an element. 
# If no element has two occurrences, then return 0.

# Examples:

# Input: arr[] = [1, 1, 2, 2, 2, 1]
# Output: 5
# Explanation: distance for 1 is: 5-0 = 5, distance for 2 is : 4-2 = 2, So max distance is 5.
# Input: arr[] = [3, 2, 1, 2, 1, 4, 5, 8, 6, 7, 4, 2]
# Output: 10
# Explanation: maximum distance for 2 is 11-1 = 10, maximum distance for 1 is 4-2 = 2 ,
# maximum distance for 4 is 10-5 = 5, So max distance is 10.

class Solution:
    # Your task is to Complete this function
    # functtion should return an integer
    def maxDistance(self, arr):
        # Code here
        # current_idx - first_freq[value]
        fst_freq={}
        max_distance = 0
        for i in range(len(arr)):
            if arr[i] in fst_freq:
                max_distance = max(max_distance, i - fst_freq[arr[i]])
            else:
                fst_freq[arr[i]] = i
        return max_distance

    
x=Solution()
print(x.maxDistance([1,2,1,3,4]))


class Solution:
    def maximum_distance(self, arr):
        first_index = {}
        max_distance = 0

        for idx, value in enumerate(arr):
            if value in first_index:
                max_distance = max(max_distance, idx - first_index[value])
            else:
                first_index[value] = idx

        return max_distance


x=Solution()
print(x.maximum_distance([1,2,1,3,4]))