# You are given an array arr[] and an integer target. 
# You have to count all pairs in the array such that their sum is equal to the given target.

# Examples:

# Input: arr[] = [1, 5, 7, -1, 5], target = 6 
# Output: 3
# Explanation: Pairs with sum 6 are (1, 5), (7, -1) and (1, 5). 
# Input: arr[] = [1, 1, 1, 1], target = 2 
# Output: 6
# Explanation: Pairs with sum 2 are (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1)


class Solution:
    def countPairs(self, arr, target):
        #code here
        n = len(arr)
        count = 0
        for i in range(n):
            for j in range(i+1, n):
                if arr[i] + arr[j] == target:
                    count += 1
        return count 
         
         
       
x=Solution()
print(x.countPairs([1, 5, 7, -1, 5],6))

class optimizedSol:
    def countAllPairs(self, arr, target):
        freq = {}
        count = 0

        for num in arr:
            need = target - num
            if need in freq:
                count += freq[need]
    
            freq[num] = freq.get(num, 0) + 1

        return count


c = optimizedSol()
print(c.countAllPairs([1, 5, 7, -1, 5], target = 6))
            
            