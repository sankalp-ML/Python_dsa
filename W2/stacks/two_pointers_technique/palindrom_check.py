# check if a given string is palindrom

class Solution:
    def palindrome(seld, s):
        left, right = 0, len(s) -1
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
    
x=Solution()
print(x.palindrome('malayalam'))