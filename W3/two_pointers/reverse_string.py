#using two pointers


class Solution:
    def reverse_string(self,s):
        s = list(s)
        left = 0
        right = len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
        return ''.join(s)

x=Solution()
s='malayalam'
print(x.reverse_string(s))