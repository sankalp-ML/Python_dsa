def reverseString(s):
    #code here
    return s[::-1]

print(reverseString("Hello"))


#other method
s = "python"
rev = ''.join(reversed(s))
print(rev)

res = ''
for i in s:
    res = i + res
print(res)
    
