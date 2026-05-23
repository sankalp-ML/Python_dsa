# The stock span problem is a financial problem where we have a series of daily price quotes for a stock and
# we need to calculate the span of stock price for all days.
# You are given an array arr[] representing daily stock prices, 
# the stock span for the i-th day is the number of consecutive days up to day i (including day i itself) 
# for which the price of the stock is less than or equal to the price on day i. 
# Return the span of stock prices for each day in the given sequence.

# Examples:

# Input: arr[] = [100, 80, 90, 120]
# Output: [1, 1, 2, 4]
# Explanation: Traversing the given input span 100 is greater than equal to 100 and 
# there are no more days behind it so the span is 1, 
# 80 is greater than equal to 80 and smaller than 100 so the span is 1, 
# 90 is greater than equal to 90 and 80 so the span is 2, 120 is greater than 90, 
# 80 and 100 so the span is 4. So the output will be [1, 1, 2, 4].

class Solution:
    def CalculateSpan(self, arr):
        n = len(arr)
        res = [1] * n
        for i in range(n-1,-1,-1):
            count = 0
            for j in range(i-1, n):
                if arr[j] <= arr[i]:
                    count += 1
            res[i] = count
        return res

x = Solution()
print(x.CalculateSpan([100, 80, 90, 120]))


#correctsolution
class Solution:
    def calculateSpan(self, arr):
        n = len(arr)
        span = [0] * n
        stack = []

        for i in range(n):
            while stack and arr[stack[-1]] <= arr[i]:
                stack.pop()
            if not stack:
                span[i] = i + 1
            else:
                span[i] = i - stack[-1]
            stack.append(i)
        return span


x = Solution()
print(x.calculateSpan([100, 80, 90, 120]))


#minimalizedSolution
def calculateSpan(arr):
    n = len(arr)
    span = [1] * n

    for i in range(1, n):
        j = i - 1
        while j >= 0 and arr[i] >= arr[j]:
            span[i] += 1
            j -= 1

    return span


arr = [10, 4, 5, 90, 120, 80]
print(*calculateSpan(arr))
