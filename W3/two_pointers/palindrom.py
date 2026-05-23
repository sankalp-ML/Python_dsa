#using two pointers

class Solution:
    def palindrome(self,s):
        s = list(s)
        left = 0
        right = len(s) - 1
        while left< right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True


x=Solution()
s='sankalp'
print(x.palindrome(s))
        